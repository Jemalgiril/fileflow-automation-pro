install:
	pip install -r requirements.txt

run:
	python -m app.main --preset generic --input-dir sample_data/messy_files

ui:
	streamlit run app/ui.py

test:
	pytest -q
