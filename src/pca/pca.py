import pandas as pd
from typing import Tuple, Any
from sklearn.decomposition import PCA
from src.config import config

def check_variances(data: pd.DataFrame) -> Tuple[Any, str]:
    # make the pca obj
    pca = PCA(random_state=config.RANDOM_STATE)
    # fit pca to data
    pca.fit(data)

    # show the pca result
    print('Explained variance using n_components:\n')
    for i in range(1, len(pca.explained_variance_ratio_)):
        sum_of_var_n = sum(pca.explained_variance_ratio_[:i]*100)
        print(f'n_component: {i}, % variance explained: {sum_of_var_n:.2f}%')

def pca_fit(data: pd.DataFrame, n_comp: int) -> Tuple[Any, pd.DataFrame]:
    # define pca obj
    pca = PCA(n_components=n_comp, random_state=config.RANDOM_STATE)
    
    # fit pca to data
    pca.fit(data)
    print(f'PCA with n_components: {n_comp} is fitted.')

    # extract the eigenvectors to dataframe
    pca_components = pd.DataFrame(
        data=pca.components_[:n_comp],
        columns=data.columns)
    
    return pca, pca_components

def pca_transform(data: pd.DataFrame, pca_obj: Any) -> pd.DataFrame:
    data_pca = pca_obj.transform(data)
    cols = [f'PC_{i}' for i in range(data_pca.shape[1])]
    data_pca = pd.DataFrame(
        data=data_pca,
        index=data.index,
        columns=cols
    )

    return data_pca