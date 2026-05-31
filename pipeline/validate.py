import duckdb

db_path = "ventes.duckdb"
required_columns = {"date", "produit", "categorie", "quantite", "prix_unitaire", "ville"}

con = duckdb.connect(db_path)
columns = con.execute("DESCRIBE ventes_raw").fetchall()
existing_columns = {col[0] for col in columns}

missing = required_columns - existing_columns
if missing:
    raise ValueError(f"Colonnes manquantes : {missing}")

query = "SELECT COUNT(*) FROM ventes_raw WHERE produit IS NULL OR quantite IS NULL OR prix_unitaire IS NULL"
null_count = con.execute(query).fetchone()[0]
con.close()

if null_count > 0:
    raise ValueError(f"Donnees invalides : {null_count} lignes incompletes")
else:
    print("Validation reussie : schema et qualite minimale OK")
