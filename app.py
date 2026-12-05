from src.MLproject.logger import logging
from src.MLproject.exception import CustomException
import sys
from src.MLproject.components.data_ingestion import DataIngestion



if __name__=="__main__":
    logging.info("The execution has started")

if __name__=="__main__":
    logging.info("The execution has started")

    try:
        data_ingestion=DataIngestion()
        train_data_path,test_data_path=data_ingestion.initiate_data_ingestion()

        
    except Exception as e:
        logging.info("Custom Exception")
        raise CustomException(e,sys)
