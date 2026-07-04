# Customer Segmentation using K-Means Clustering

## Project Overview

This project segments customers into different groups using the K-Means Clustering algorithm based on their Annual Income and Spending Score.

## Features

- Customer dataset generation
- Data preprocessing
- K-Means clustering
- Elbow Method for selecting clusters
- Customer segmentation visualization
- Clustered dataset generation

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn

## Project Structure

Customer-Segmentation-Project/
├── Dataset/
│   ├── customers.csv
│   └── customer_segments.csv
├── Images/
│   ├── elbow_method.png
│   └── customer_clusters.png
├── generate_dataset.py
├── customer_segmentation.py
├── requirements.txt
└── README.md

## How to Run

1. Install dependencies:

pip install -r requirements.txt

2. Generate the dataset:

python generate_dataset.py

3. Run the clustering program:

python customer_segmentation.py

## Output

- Elbow Method graph
- Customer Cluster graph
- Segmented customer dataset

## Author

Ankit Kumar
