#!/usr/bin/env python3
"""Module for evaluating the optimal number of clusters."""

from sklearn import metrics

K_Means = __import__('2-k_means').K_Means


def optimal_k(X, max_clusters, random_state):
    """Evaluate K-Means using inertia and silhouette scores."""
    clusters = []
    inertias = []
    silhouettes = []

    for k in range(2, max_clusters + 1):
        model = K_Means(X, k, random_state)

        clusters.append(k)
        inertias.append(model.inertia_)
        silhouettes.append(metrics.silhouette_score(X, model.labels_))

    return clusters, inertias, silhouettes
