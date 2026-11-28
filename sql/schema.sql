-- Création de la table des ventes validées avec contraintes d'intégrité

CREATE TABLE IF NOT EXISTS ventes_validees (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date_vente TEXT NOT NULL,
    client TEXT NOT NULL,
    produit TEXT NOT NULL,
    quantite INTEGER NOT NULL CHECK (quantite > 0),
    prix_unitaire REAL NOT NULL CHECK (prix_unitaire >= 0),
    montant_total REAL NOT NULL,
    date_import TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    -- Contrainte d'unicité métier pour bloquer les doublons entre deux exécutions
    UNIQUE(date_vente, client, produit, quantite, prix_unitaire)
);

-- Création d'index pour accélérer les recherches par client et par date
CREATE INDEX IF NOT EXISTS idx_ventes_client ON ventes_validees(client);
CREATE INDEX IF NOT EXISTS idx_ventes_date ON ventes_validees(date_vente);