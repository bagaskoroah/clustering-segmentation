from sklearn.preprocessing import StandardScaler
import pandas as pd
from typing import Any, Tuple

def scaler(data: pd.DataFrame) -> Tuple[Any, pd.DataFrame]:
    scaler = StandardScaler()
    scaler.fit(data)

    scaled_data = pd.DataFrame(
        data=scaler.transform(data),
        index=data.index,
        columns=data.columns
    )

    return scaler, scaled_data