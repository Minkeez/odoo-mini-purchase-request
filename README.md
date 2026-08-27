# Odoo Mini Purchase Request

![request-approved](/docs/screenshots/request-approved.png)

A hands-on Odoo 19 custom module implementing
a simple Purchase Request workflow.

## Features:
- Purchase Request header and lines
- Draft → Submitted → Approved workflow
- Many2one / One2many relationships
- Computed totals
- Data validation
- Access Control Lists
- Odoo XML List/Form views
- Docker development environment

## Architecture:
```text
Purchase Request
        |
        | One2many
        v
Purchase Request Lines
```

```text
Purchase Request
        |
        | Many2one
        v
res.users
```

## Tech Stack

- Odoo 19
- Python
- PostgreSQL
- XML
- Docker Compose

## What I Learned

- Odoo ORM
- Models and recordsets
- @api.depends
- @api.constrains
- Many2one / One2many
- ACL
- Actions, menus and views
- Business workflow design

## Run Instructions
1. run docker compose
```bash
docker compose up -d
```

2. open web page
```text
http://localhost:8069
```

3. finally
```text
Apps
→ Update Apps List
→ Search "Mini Purchase Request"
→ Activate
```