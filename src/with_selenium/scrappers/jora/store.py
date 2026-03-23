from pydantic import BaseModel, Field
from typing import List, Optional
# import pandas as pd
# import sqlite3

class JORA_STORE(BaseModel):
    title: str = Field(default="", alias="job_title")
    company: str = Field(default="")
    location: str = Field(default="")
    badges: List[str] = Field(default_factory=list)
    abstract: List[str] = Field(default_factory=list)
    rating: Optional[str] = Field(default=None)


# def save_job_data(jobs: List[JORA_STORE], path:str)->None:
#     if not jobs:
#         print('NO JOBS FOUND')
#         return
    
#     csv_path = f"{path}.csv"
#     xlsx_path = f"{path}.xlsx"
#     db_path = f"{path}.db"
#     data = []
#     for job in jobs:
#         row = job.model_dump()
#         row['badges'] = ", ".join(row['badges'])
#         row['abstract'] = " | ".join(row['abstract'])
#         data.append(row)

#     df = pd.DataFrame(data)
#     df.to_csv(csv_path, index=False, header=True, encoding='utf-8-sig')
#     df.to_excel(xlsx_path, index=False, header=True, encoding='utf-8-sig')

#     # save to 
#     conn = sqlite3.connect(db_path)
#     df.to_sql("jobs", conn, if_exists="replace", index=False)
#     conn.close()