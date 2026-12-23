# Kredit kartı fırıldaqçılığının aşkarlanması

Kaggle-dakı [Credit Card Fraud Detection](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud) dataseti üzərində maşın öyrənməsi layihəsi və Django demo.

## Nəticə

Ən yaxşı model: Random Forest (class weights), threshold 0,05.

| Metrik | Test datası |
|---|---|
| AUPRC | 0,796 |
| Recall | 81,7% (71 saxtadan 58-i) |
| Precision | 66,7% |

Altı variantın müqayisəsi `fraud_detection_results.ipynb` faylındadır.

## Struktur

| Yol | Nədir |
|---|---|
| `fraud_detection_results.ipynb` | İşlədilmiş notebook: nəticələr və qrafiklər |
| `fraud_detection_starter.ipynb` | Eyni notebook, çıxışsız |
| `models/fraud_model.joblib` | Öyrədilmiş model, threshold və sütunlar |
| `figures/` | Notebook-dan çıxarılmış qrafiklər |
| `scripts/make_samples.py` | Demo üçün test datasından nümunələr seçir |
| `web/` | Django demo |

## Demonu işə salmaq

Python 3.14 ilə yoxlanıb. Demo üçün dataset lazım deyil.

```bash
pip install -r requirements.txt
python web/manage.py runserver
```

Sonra brauzerdə http://localhost:8000 ünvanını açın.

Demodakı hazır nümunələr test datasındandır və yalnız modelin düz qərar verdiyi əməliyyatlardan seçilib. Modelin real keyfiyyətini yuxarıdakı cədvəl göstərir.

## Notebook-u işlətmək

Dataset ölçüsünə görə (~150 MB) repo-da yoxdur. Onu Kaggle-dan endirib `data/creditcard.csv` kimi saxlayın, sonra:

```bash
jupyter notebook fraud_detection_starter.ipynb
```

## Testlər

```bash
cd web
pytest
```
