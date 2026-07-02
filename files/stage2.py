import numpy as np
import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error,mean_squared_error,r2_score
data=pd.read_csv("Dataset/Kdramas dataset (2021-2025).csv")
df=pd.DataFrame(data)
# Encoding the data:
le=LabelEncoder()
categorical_cols = [
    "genres",
    "mainLead1",
    "mainLead2",
    "writer",
    "director"
]

df = pd.get_dummies(df, columns=categorical_cols)


#splitting the Data:
X_drop=df.drop(["Unnamed: 0","rating","title","synopsis","id","startYear","endYear","image_url"],axis=1)#everthing except rating is in feature as rating is in label, title is dropped because it doesnot helpin the training of the model
y=df["rating"]
X_train,X_test,y_train,y_test=train_test_split(X_drop,y,test_size=0.2,random_state=42)
print(X_train.shape)
print(X_test.shape)
print(y_train.shape)
print(y_test.shape)

model=LinearRegression()
model.fit(X_train,y_train)
y_predict=model.predict(X_test)
print(y_predict)
print(y_test.head())
mae=mean_absolute_error(y_test,y_predict)
mse=mean_squared_error(y_test,y_predict)
rmse=np.sqrt(mse)
r2=r2_score(y_test,y_predict)
print(mae)
print(mse)
print(rmse)
print(r2)


