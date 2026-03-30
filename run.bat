@echo off

echo Starting ML Automation Pipeline...

REM Step 1: Data Preprocessing
python preprocess.py

REM Step 2: Model Training
python train.py

echo Automation pipeline completed successfully!
pause