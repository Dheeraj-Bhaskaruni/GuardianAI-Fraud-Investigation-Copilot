# ❄️ Deploying to Snowflake (Snowpark Container Services)

You can use your **$400 credits** to run this app on Snowflake's infrastructure!
We will use **Snowpark Container Services (SPCS)**.

## Phase 1: Setup Snowflake (SQL)
1.  Log in to your Snowflake Console.
2.  Open a new Worksheet.
3.  Copy and Paste the contents of `setup_snowflake.sql`.
4.  Run all the commands (Select All -> Run).
5.  **Important**: Look at the **Results Table** at the bottom of the screen.
    *   Find the column named `repository_url`.
    *   It will look like: `org-account.registry.snowflakecomputing.com/guardian_db/public/images`
    *   **Copy this URL**. You will need it for the next steps.
    *   *Missed it?* Just run this SQL command again:
        ```sql
        SHOW IMAGE REPOSITORIES IN SCHEMA guardian_db.public;
        ```

## Phase 2: Upload Your App to Snowflake (Terminal)
**Concept**: We are **not** using GitHub here. We are uploading your "Built App" (Docker Images) directly from your laptop to Snowflake's secure storage (called an Image Repository).

1.  **Login to Snowflake's Secure Storage**:
    *   This command connects your local Docker to Snowflake.
    *   **Command**:
        ```bash
        docker login <YOUR_REPOSITORY_URL>
        ```
    *   **Username**: Your Snowflake username.
    *   **Password**: Your Snowflake password.

2.  **Build and Tag Images (CRITICAL STEP)**:
    Since you are on a Mac (ARM chip) and Snowflake is Intel (x86), you **MUST** use `--platform linux/amd64`.

    *(Replace `<REPO_URL>` with your actual URL)*
    ```bash
    # 1. Qdrant (Pull the Intel version)
    docker pull --platform linux/amd64 qdrant/qdrant:latest
    docker tag qdrant/qdrant:latest <REPO_URL>/qdrant

    # 2. API (Build for Intel)
    docker build --platform linux/amd64 -t <REPO_URL>/api -f guardian_ai/Dockerfile guardian_ai

    # 3. Dashboard (Build for Intel)
    docker build --platform linux/amd64 -t <REPO_URL>/dashboard -f guardian_ai/Dockerfile guardian_ai
    ```

3.  **Push Images**:
    ```bash
    docker push <REPO_URL>/qdrant
    docker push <REPO_URL>/api
    docker push <REPO_URL>/dashboard
    ```

## Phase 3: Launch Service (SQL)
Back to Snowflake Worksheet.

1.  Open `snowflake_service.yml` in VS Code.
2.  Replace `<YOUR_OPENAI_KEY>` with your actual key.
3.  Copy the content.
4.  Run this SQL command (paste the YAML inside the quotes):

```sql
USE ROLE guardian_role;
CREATE SERVICE guardian_service
  IN COMPUTE POOL guardian_pool
  FROM SPECIFICATION $$
    spec:
  containers:
    - name: qdrant
      image: /guardian_db/public/images/qdrant
      env:
        QDRANT__SERVICE__GRPC_PORT: "6334"
      volumeMounts:
        - name: qdrant-storage
          mountPath: /qdrant/storage

    - name: api
      image: /guardian_db/public/images/api
      env:
        QDRANT_HOST: localhost
        QDRANT_PORT: 6333
        OPENAI_API_KEY: sk-proj-placeholder-key  # <--- REPLACE WITH YOUR KEY

      dependsOn:
        - qdrant

    - name: dashboard
      image: /guardian_db/public/images/dashboard
      env:
        API_URL: http://localhost:8000/predict
      dependsOn:
        - api

  endpoints:
    - name: dashboard
      port: 8501
      public: true

  volumes:
    - name: qdrant-storage
      source: local

  $$;
```

5.  **Check Status**:
    ```sql
    CALL SYSTEM$GET_SERVICE_STATUS('guardian_service');
    ```

6.  **Get Public URL**:
    ```sql
    SHOW ENDPOINTS IN SERVICE guardian_service;
    ```
    Copy the `ingress_url` and paste it in your browser! 🚀
