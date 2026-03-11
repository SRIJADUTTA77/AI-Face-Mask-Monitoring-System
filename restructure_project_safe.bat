@echo off
echo ==========================================
echo AI FACE MASK SYSTEM - SAFE PROJECT BUILDER
echo ==========================================

echo Creating clean project structure...

mkdir app 2>nul
mkdir app\database 2>nul
mkdir detection 2>nul
mkdir models 2>nul
mkdir utils 2>nul
mkdir web 2>nul
mkdir web\templates 2>nul
mkdir web\snapshots 2>nul
mkdir training 2>nul
mkdir docs 2>nul
mkdir data_sample 2>nul
mkdir logs 2>nul

echo.
echo Searching and copying files...

REM -----------------------
REM MAIN APPLICATION FILES
REM -----------------------

for /r %%f in (app.py) do copy "%%f" app\
for /r %%f in (clean_db.py) do copy "%%f" app\ 2>nul
for /r %%f in (init_db.py) do copy "%%f" app\ 2>nul

REM -----------------------
REM DETECTION MODULE
REM -----------------------

for /r %%f in (mask_detector.py) do copy "%%f" detection\ 2>nul
for /r %%f in (yolo_detector.py) do copy "%%f" detection\ 2>nul

REM -----------------------
REM MODELS
REM -----------------------

for /r %%f in (*.h5) do copy "%%f" models\
for /r %%f in (*.pt) do copy "%%f" models\

REM -----------------------
REM UTILS
REM -----------------------

for /r %%f in (alerts.py) do copy "%%f" utils\
for /r %%f in (db_logger.py) do copy "%%f" utils\
for /r %%f in (live_tools.py) do copy "%%f" utils\
for /r %%f in (overlay.py) do copy "%%f" utils\
for /r %%f in (haarcascade_frontalface_default.xml) do copy "%%f" utils\

REM -----------------------
REM WEB FILES
REM -----------------------

for /r %%f in (index.html) do copy "%%f" web\templates\
for /r %%f in (audit_view.html) do copy "%%f" web\templates\

REM -----------------------
REM TRAINING FILES
REM -----------------------

for /r %%f in (train_model.py) do copy "%%f" training\ 2>nul
for /r %%f in (mobilenet_train.py) do copy "%%f" training\ 2>nul
for /r %%f in (data_preparation.py) do copy "%%f" training\ 2>nul
for /r %%f in (prepare_validation_set.py) do copy "%%f" training\ 2>nul

REM -----------------------
REM DOCUMENTATION
REM -----------------------

for /r %%f in (*.pdf) do copy "%%f" docs\
for /r %%f in (*flowchart*.png) do copy "%%f" docs\
for /r %%f in (*model*.png) do copy "%%f" docs\

REM -----------------------
REM CREATE GITIGNORE
REM -----------------------

echo Creating .gitignore file...

echo __pycache__/>>.gitignore
echo *.pyc>>.gitignore
echo logs/>>.gitignore
echo web/snapshots/>>.gitignore
echo app/database/violations.db>>.gitignore

echo.
echo ==========================================
echo PROJECT STRUCTURE CREATED SUCCESSFULLY
echo ==========================================
pause
