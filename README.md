# ProcureIQ — DEVL Mini Project
Supplier Risk, Procurement and Inventory Optimization

## Included modules
- Dashboard KPIs and inventory value
- Supplier directory and supplier entry
- Materials master, stock, reorder levels and unit cost
- Purchase order creation and tracking
- Goods receipt and quality inspection (accepted/rejected)
- Automatic stock increase for accepted receipts
- Production demand planning
- Low-stock and overdue-delivery alerts
- Supplier scorecard (on-time delivery and rejection rate)
- Projected inventory and shortage-risk analysis
- CSV export for suppliers, inventory and purchase orders
- SQLite database with sample records on first run

## Run in VS Code (Windows 10/11)
1. Extract this ZIP.
2. Open VS Code → File → Open Folder → select `ProcureIQ_Complete_Project`.
3. Open Terminal → New Terminal.
4. Run these commands one by one:

```powershell
py -m venv .venv
.venv\\Scripts\\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python app.py
```

If PowerShell blocks activation, use Command Prompt terminal and run:
```bat
.venv\\Scripts\\activate.bat
```

5. Open `http://127.0.0.1:5000` in your browser.

## Database
`procureiq.db` is created automatically. Delete it while the app is stopped to reset demo data.

## Notes
The original problem-statement image was unavailable during preparation, so this ZIP is based on the project title and requirements discussed in chat; it cannot be certified as an exact match to every line of the original statement. The risk formula is an illustrative student-project metric. This demo does not yet include authentication, user roles, supplier document uploads, email/SMS notifications or enterprise audit logging.
