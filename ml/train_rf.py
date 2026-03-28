from sklearn.ensemble import RandomForestClassifier
from ml.dataset import X_test, X_train, y_test, y_train
import joblib


rf_model = RandomForestClassifier(n_estimators=100)
rf_model.fit(X_train, y_train)
joblib.dump(rf_model, "ml/rf_model.pkl")
