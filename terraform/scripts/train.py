# train.py
import argparse
import os
import pandas as pd
import glob
import xgboost as xgb

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument('--train', type=str, default=os.environ.get('SM_CHANNEL_TRAIN'))
    parser.add_argument('--model-dir', type=str, default=os.environ.get('SM_MODEL_DIR'))
    args = parser.parse_args()

    # Read all CSV files from the training directory
    csv_files = glob.glob(os.path.join(args.train, '*.csv'))
    if not csv_files:
        raise FileNotFoundError(f"No CSV files found in training directory: {args.train}")

    # Concatenate all CSV files into one DataFrame
    df_list = [pd.read_csv(file) for file in csv_files]
    train_data = pd.concat(df_list, ignore_index=True)

    # Check required columns
    required_columns = {'avg_temperature', 'avg_humidity'}
    if not required_columns.issubset(train_data.columns):
        missing = required_columns - set(train_data.columns)
        raise ValueError(f"Missing required columns in training data: {missing}")

    # Prepare features and label
    X = train_data[['avg_humidity']]
    y = train_data['avg_temperature']

    # Train XGBoost regressor
    model = xgb.XGBRegressor()
    model.fit(X, y)

    # Save the model
    model_path = os.path.join(args.model_dir, 'model.xgb')
    model.save_model(model_path)
    print(f"Model saved to {model_path}")
