RAW_PATH = 'data/raw/customer_segmentation.csv'
PROCESSED_PATH = 'data/processed/segmentation_cleaned.csv'
PCA_PATH = 'data/pca_data/segmentation_pca.csv'
PCA_OBJECT = 'object/pca/pca_object.pkl'
SCALER = 'object/pca/scaler.pkl'

COLUMNS_TO_CLUSTER = ['Year_Birth', 'Income',
       'Recency', 'NumDealsPurchases', 'NumWebPurchases',
       'NumCatalogPurchases', 'NumStorePurchases', 'NumWebVisitsMonth',
       'Complain', 'Z_CostContact', 'Z_Revenue', 'Response', 'TotalChildren',
       'TotalSpent', 'TotalAccCmp', 'Age']

RANDOM_STATE = 123
MAX_ITER = 1000
