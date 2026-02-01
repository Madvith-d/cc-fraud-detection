# Credit Card Fraud Detection App
(IMP : NEED DOCKER TO RUN THIS APP)
## Prerequisites
- Docker
- Docker Compose

## Run Application
1.Clone this repo first
    ```bash
    git clone https://github.com/madvith/credit-card-fraud-detection.git
    cd credit-card-fraud-detection
    ```
2. Build and start the container:
   ```bash
   docker compose up --build
   ```

3. Access the application in your browser:
   http://localhost:8501
    
## Stop Application

To stop the container, press `Ctrl+C` or run:
```bash
docker compose down
```

## Directory Structure
- `app.py`: Main application file.
- `model/`: Directory containing the trained model.
- `data/`: Directory for datasets.
