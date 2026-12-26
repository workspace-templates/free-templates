---
license: cc-by-4.0
language:
  - en
pretty_name: Free Office and Google Workspace Templates Catalogue
size_categories:
  - 1K<n<10K
task_categories:
  - text-classification
  - text-retrieval
tags:
  - templates
  - google-docs
  - google-sheets
  - google-slides
  - excel
  - word
  - powerpoint
  - productivity
configs:
  - config_name: default
    data_files: templates.jsonl
---

# Free Office and Google Workspace Templates Catalogue

A list of 7,114 free templates from [WorkspaceTemplates.com](https://workspacetemplates.com/): budgets,
trackers, resumes, letters, planners, reports, slide decks and more. Each row describes one template and
links to its page, where it can be copied in Google or downloaded.

The template files are not in the dataset. We make the templates and run the site.

## Fields

| Field | Meaning |
| --- | --- |
| `id` | Short name, unique; the last part of the page address |
| `title` | Name of the template |
| `description` | One or two sentences on what it does |
| `category` | One of 11 categories (table below) |
| `type` | Kind of file, such as document or spreadsheet |
| `made_for` | App it was designed in |
| `download_formats` | File types offered, such as `docx` or `xlsx` |
| `tags` | Search words |
| `google_copy` | Whether a one-click Google copy exists |
| `price` | `free` for every row |
| `updated` | Date of the last change |
| `url` | Page of the template |

`templates.jsonl` keeps lists as lists. `templates.csv` joins them with `; `.

## Categories

| Category | Templates |
| --- | --- |
| careers | 1,076 |
| education | 983 |
| holidays | 758 |
| finance | 719 |
| human-resources | 694 |
| personal | 665 |
| business-operations | 626 |
| project-management | 571 |
| sales | 347 |
| marketing | 338 |
| developer-workflows | 337 |

## Uses

- Test search and retrieval over short product-style descriptions.
- Train or test a classifier on the 11 categories.
- Let an assistant find a fitting template and link to it.

## Limits

- English only, and written mostly for readers in the United States and Canada.
- Descriptions were written by the publisher, with help from AI tools, so their style is uniform.
- Categories were set by the publisher, and some templates could fit in two.

## Licence

The dataset is [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): credit WorkspaceTemplates.com with a
link. The templates have their own [terms of use](https://workspacetemplates.com/terms/): free for personal and
commercial work, not for resale or re-upload as templates.

Updated 2026-12-26.
