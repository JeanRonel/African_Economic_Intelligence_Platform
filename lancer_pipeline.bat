@echo on
cd /d C:\Users\DELL\Desktop\African_Economic_Intelligence
call C:\Users\DELL\Anaconda\Scripts\activate.bat African_Economic_Intelligence

python -m src.extract.collecte_et_sauvegarde_donnees
if errorlevel 1 goto fin

python -m src.transform.traitement_structure_donnees
if errorlevel 1 goto fin

python -m src.load.connexion_BD
:fin
pause