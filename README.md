
# Iris Flower Classification, AWS Cloud Deployment

## Project Overview

This project demonstrates the deployment of a locally trained Machine Learning model to an AWS EC2 virtual machine.

The model predicts the species of an Iris flower using four measurements.

## Machine Learning Model

- Problem type: Multiclass classification
- Algorithm: Logistic Regression
- Preprocessing: StandardScaler
- Framework: Scikit-learn
- Dataset: Iris dataset
- Evaluation: Accuracy, classification report, confusion matrix

The preprocessing and classifier are saved together in a Scikit-learn Pipeline.

## AWS Services

- Amazon S3: Stores the trained model and metadata.
- AWS IAM: Controls access to S3.
- Amazon EC2: Hosts the inference application.

## Architecture

1. Train the model locally.
2. Save the model and metadata.
3. Upload artifacts to a private S3 bucket.
4. Create an EC2 Ubuntu instance.
5. Attach an IAM role to EC2.
6. Download model artifacts from S3.
7. Run a FastAPI inference application on EC2.
8. Send prediction requests through an SSH tunnel.

## Project Structure

```text
aws_cloud_deployment/
├── notebooks/
│   └── 01_iris_model_training.ipynb
├── artifacts/
│   ├── iris_model.joblib
│   └── metadata.json
├── app.py
├── README.md
└── .gitignore
```

## Local Model Training

The model was trained using the Iris dataset and saved as:

- `artifacts/iris_model.joblib`
- `artifacts/metadata.json`

## API

### Health Check

GET `/health`

### Prediction

POST `/predict`

Request:

```json
{
    "features": [5.1, 3.5, 1.4, 0.2]
}
```

Example response:

```json
{
    "predicted_class": 0,
    "predicted_flower": "setosa"
}
```

Feature order:

1. Sepal length
2. Sepal width
3. Petal length
4. Petal width

## Run the API on EC2

Activate the Python environment:

```bash
source venv/bin/activate
```

Start the API:

```bash
uvicorn app:app --host 127.0.0.1 --port 8000
```

For local testing through an SSH tunnel:

```bash
ssh -i ~/.ssh/iris-cloud-key.pem \
    -L 8000:127.0.0.1:8000 \
    ubuntu@YOUR_EC2_PUBLIC_IP
```

Open:

`http://127.0.0.1:8000/docs`

## Security

- S3 bucket blocks public access.
- EC2 accesses S3 through an IAM role.
- SSH access is restricted to the administrator's IP.
- The API port is not publicly exposed.
- Private keys and AWS credentials are excluded from Git.

## Cost Management

AWS resources used in this project can incur charges. The EC2 instance, EBS storage, public IPv4 address, and S3 usage should be reviewed.

After testing, terminate the EC2 instance and remove unused AWS resources.

## Limitations

This is a learning deployment, not a production service.

The API is accessed through an SSH tunnel. Production deployment would require additional controls such as HTTPS, stronger application access controls, and a production hosting configuration.
