import numpy as np
from sklearn.base import BaseEstimator, TransformerMixin

class IQRCapper(BaseEstimator, TransformerMixin):
    """Clip the distance column using fences learned from training rows only."""
    def __init__(self, column_index):
        self.column_index = column_index

    def fit(self, X, y=None):
        q1, q3 = np.percentile(X[:, self.column_index], [25, 75])
        self.lower_ = max(0, q1 - 1.5 * (q3 - q1))
        self.upper_ = q3 + 1.5 * (q3 - q1)
        return self

    def transform(self, X):
        X = X.copy()
        X[:, self.column_index] = X[:, self.column_index].clip(self.lower_, self.upper_)
        return X

    def get_feature_names_out(self, input_features=None):
        return np.asarray(input_features, dtype=object)
