#!/usr/bin/env python3
"""Module for feature standardization."""

from sklearn import preprocessing


def Standardize(X):
    """Standardize the features of the input data."""
    scaler = preprocessing.StandardScaler()
    return scaler.fit_transform(X)
