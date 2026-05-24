import pandas as pd
import joblib
import os
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OrdinalEncoder
from sklearn.tree import DecisionTreeClassifier

def main():
    # Load and rename columns
    df = pd.read_csv('car_evaluation.csv', header=None)
    df.columns = ['buying', 'maint', 'doors', 'persons', 'lug_boot', 'safety', 'class']

    # Clean data
    df['doors'] = df['doors'].replace('5more', '5').astype(int)
    df['persons'] = df['persons'].replace('more', '5').astype(int)

    X = df.drop('class', axis=1)
    y = df['class']

    # Train/Test Split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=15)

    # Preprocessing
    buying_cats = ['low', 'med', 'high', 'vhigh']
    maint_cats = ['low', 'med', 'high', 'vhigh']
    lug_boot_cats = ['small', 'med', 'big']
    safety_cats = ['low', 'med', 'high']

    preprocessor = ColumnTransformer(
        transformers=[
            ('cat', OrdinalEncoder(categories=[buying_cats, maint_cats, lug_boot_cats, safety_cats]), 
             ['buying', 'maint', 'lug_boot', 'safety'])
        ],
        remainder='passthrough'
    )

    X_train_processed = preprocessor.fit_transform(X_train)

    # Model Training & Hyperparameter Tuning
    param_grid = {
        'criterion': ["gini", "entropy", "log_loss"],
        'splitter': ["best", "random"],
        'max_depth': [1, 2, 3, 4, 5, 15, None],
        'max_features': ["sqrt", "log2", None]
    }

    dt = DecisionTreeClassifier(random_state=15)
    grid_search = GridSearchCV(dt, param_grid, cv=5, scoring='accuracy', n_jobs=-1)
    grid_search.fit(X_train_processed, y_train)

    print(f"Best params: {grid_search.best_params_}")
    print(f"Best cross-validation accuracy: {grid_search.best_score_:.4f}")

    # Save Artifacts to root directory
    base_dir = os.path.dirname(os.path.abspath(__file__))
    joblib.dump(preprocessor, os.path.join(base_dir, 'preprocessor.pkl'))
    joblib.dump(grid_search.best_estimator_, os.path.join(base_dir, 'model.pkl'))
    print("Artifacts successfully saved: preprocessor.pkl, model.pkl")

if __name__ == '__main__':
    main()