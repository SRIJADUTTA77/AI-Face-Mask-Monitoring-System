@echo off

echo ======================================
echo BUILDING CLEAN AI MASK MONITORING PROJECT
echo ======================================

set SOURCE=D:\Face-Mask-Detection-Enhance
set DEST=D:\AI-Face-Mask-Monitoring-System

echo Creating folder structure...

mkdir %DEST%\app 2>nul
mkdir %DEST%\app\database 2>nul
mkdir %DEST%\detection 2>nul
mkdir %DEST%\models 2>nul
mkdir %DEST%\utils 2>nul
mkdir %DEST%\web\templates 2>nul
mkdir %DEST%\web\snapshots 2>nul
mkdir %DEST%\training 2>nul
mkdir %DEST%\docs 2>nul
mkdir %DEST%\logs 2>nul
mkdir %DEST%\data_sample 2>nul

echo Copying core files...

copy "%SOURCE%\app\app.py" "%DEST%\app\"
copy "%SOURCE%\clean_db.py" "%DEST%\app\"
copy "%SOURCE%\init_db.py" "%DEST%\app\"

echo Copying detection modules...

copy "%SOURCE%\detection\*.py" "%DEST%\detection\"

echo Copying models...

copy "%SOURCE%\models\*.h5" "%DEST%\models\"
copy "%SOURCE%\models\*.pt" "%DEST%\models\"

echo Copying utils...

copy "%SOURCE%\utils\*.py" "%DEST%\utils\"
copy "%SOURCE%\utils\*.xml" "%DEST%\utils\"

echo Copying web templates...

copy "%SOURCE%\web\templates\*.html" "%DEST%\web\templates\"

echo Copying training scripts...

copy "%SOURCE%\training\*.py" "%DEST%\training\"

echo Copying documentation...

copy "%SOURCE%\reports\*.pdf" "%DEST%\docs\"
copy "%SOURCE%\reports\*.png" "%DEST%\docs\"

echo Copying requirements and README...

copy "%SOURCE%\requirements*" "%DEST%\"
copy "%SOURCE%\README*" "%DEST%\"

echo Creating gitignore...

echo __pycache__/ > "%DEST%\.gitignore"
echo *.pyc >> "%DEST%\.gitignore"
echo logs/ >> "%DEST%\.gitignore"
echo web/snapshots/ >> "%DEST%\.gitignore"
echo app/database/violations.db >> "%DEST%\.gitignore"

echo ======================================
echo CLEAN PROJECT CREATED SUCCESSFULLY
echo ======================================

pause
