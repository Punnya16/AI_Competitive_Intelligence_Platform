"""
Analytics Functions
"""

import pandas as pd


def sentiment_counts(df):

    return (
        df["sentiment"]
        .value_counts()
        .reset_index()
    )


def source_counts(df):

    return (
        df["Source Type"]
        .value_counts()
        .reset_index()
    )