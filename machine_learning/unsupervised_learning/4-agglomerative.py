#!/usr/bin/env python3
"""Module for agglomerative hierarchical clustering."""

from sklearn import cluster
from sklearn import metrics

Apply_PCA = __import__('1-pca').Apply_PCA


def Agglomerative_Clustering(X, n_clusters, random_state, n_components,
                            use_pca_data=True):
    """Return a fitted Ward model, fitting data, and silhouette score."""
    X_data = X
    if use_pca_data:
        X_data, _ = Apply_PCA(X, n_components, random_state)

    model = cluster.AgglomerativeClustering(n_clusters=n_clusters,
                                            linkage='ward')
    model.fit(X_data)

    silhouette = None
    if n_clusters > 1:
        silhouette = metrics.silhouette_score(X_data, model.labels_)

    return model, X_data, silhouette
