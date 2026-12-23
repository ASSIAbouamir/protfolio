# Assia Bouamir, portfolio

[![Website](https://img.shields.io/badge/website-online-0b6e6e)](https://protfolio-ten-tau.vercel.app)
![Languages](https://img.shields.io/badge/languages-English%20%7C%20French-lightgrey)
![HTML](https://img.shields.io/badge/built%20with-HTML%2C%20CSS%2C%20JavaScript-orange)

Interactive portfolio of an AI engineer and PhD student working on retrieval, language models and recommender systems.

**Visit:** [English](https://protfolio-ten-tau.vercel.app/#en) · [Français](https://protfolio-ten-tau.vercel.app/#fr)

![Portfolio preview](thumb.jpg)

## What you will find

- A view for each visitor: recruiter, researcher or student
- Projects with interactive demos
- Talks, experience and skills
- A question box that answers from the content of the page

## Featured projects

| Project | Topic |
| --- | --- |
| [PFE_IRD](https://github.com/ASSIAbouamir/PFE_IRD) | Legal question answering with multi-graph, multi-agent RAG |
| [Recommender-system](https://github.com/ASSIAbouamir/Recommender-system) | Zero-shot recommendation with retrieval and LLMs |
| [smart-cv-extractor](https://github.com/ASSIAbouamir/smart-cv-extractor) | Information extraction from resumes |
| [energy-forecasting-anomaly](https://github.com/ASSIAbouamir/energy-forecasting-anomaly) | Energy forecasting and anomaly detection |
| [injection-sql](https://github.com/ASSIAbouamir/injection-sql) | SQL injection detection |

## CV

[AI Engineer](cv/CV_Assia_Bouamir_AI_Engineer.pdf) · [Research](cv/CV_Assia_Bouamir_Research.pdf) · [Student](cv/CV_Assia_Bouamir_Student.pdf)

## Structure

| Path | Role |
| --- | --- |
| `index.html` | The whole site, in one file |
| `cv/` | The three CVs linked from the site. Do not rename them. |
| `cv-*.webp`, `thumb.jpg` | CV pages and link preview image |
| `main.py`, `routes/`, `models/`, `static/` | Former Flask version, not used by the current site |

## Run locally

```bash
git clone https://github.com/ASSIAbouamir/protfolio.git
cd protfolio
python -m http.server 8000
```

Then open `http://localhost:8000`. Vercel publishes every change made to `main`.

## Contact

[LinkedIn](https://www.linkedin.com/in/assiabouamir) · [GitHub](https://github.com/ASSIAbouamir)

© Assia Bouamir. The text, photos and CVs may not be reused without permission.
