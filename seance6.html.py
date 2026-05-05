# -*- coding: utf-8 -*-
"""
Created on Tue May  5 11:54:33 2026

@author: ordig
"""

<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <title>Séance 6 - Validation Système & Analyse de Risques</title>
    <!-- On imagine ici l'import du CSS de la DA commune -->
    <style>
        :root {
            --bg-color: #0d1117;
            --card-bg: #161b22;
            --text-main: #c9d1d9;
            --accent-blue: #58a6ff;
            --border-color: #30363d;
            --danger: #f85149;
            --success: #238636;
        }
        body {
            background-color: var(--bg-color);
            color: var(--text-main);
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            margin: 0;
            padding: 20px;
        }
        .container { max-width: 1100px; margin: auto; }
        .header-section { border-bottom: 2px solid var(--accent-blue); margin-bottom: 30px; padding-bottom: 10px; }
        .card { background: var(--card-bg); border: 1px solid var(--border-color); border-radius: 6px; padding: 20px; margin-bottom: 20px; }
        h1, h2, h3 { color: var(--accent-blue); }
        .tag { background: #1f6feb; color: white; padding: 4px 8px; border-radius: 12px; font-size: 0.8em; }
        table { width: 100%; border-collapse: collapse; margin: 15px 0; background: #0d1117; }
        th, td { border: 1px solid var(--border-color); padding: 12px; text-align: left; }
        th { background: #21262d; color: var(--accent-blue); }
        .risk-high { color: var(--danger); font-weight: bold; }
        .risk-med { color: #e3b341; }
    </style>
</head>
<body>

<div class="container">
    <div class="header-section">
        <h1>Séance 6 : Validation système et analyse de risques</h1>
        <span class="tag">4 Heures</span> <span class="tag">Norme ISO 14971</span> <span class="tag">Règlement MDR (EU) 2017/745</span>
    </div>

    <!-- Objectifs Pédagogiques -->
    <div class="card">
        <h2>8.1 Objectifs pédagogiques</h2>
        <ul>
            <li>Comprendre la classification des dispositifs médicaux (Classes I, IIa, IIb, III).</li>
            <li>Appliquer la norme ISO 14971 : construction d'une matrice de gravité/probabilité.</li>
            <li>Identifier les dangers (mesures erronées, latence réseau, cybersécurité).</li>
            <li>Définir des mesures de réduction de risques (chiffrement TLS, authentification).</li>
        </ul>
    </div>

    <!-- Travail Guidé & Classification -->
    <div class="card">
        <h2>8.4 Travail guidé</h2>
        <h3>Étape 1 : Classification MDR</h3>
        <p>Le dispositif est généralement classé en <strong>IIa ou IIb</strong> car il mesure des paramètres vitaux et fournit des alertes.</p>
        
        <h3>Étape 2 & 3 : Identification et Évaluation des Risques</h3>
        <p>Liste des dangers potentiels identifiés :</p>
        <table>
            <thead>
                <tr>
                    <th>Danger</th>
                    <th>Gravité</th>
                    <th>Probabilité</th>
                    <th>Niveau de Risque</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td>Mauvaise calibration du capteur</td>
                    <td>Majeure</td>
                    <td>Rare</td>
                    <td class="risk-med">Moyen</td>
                </tr>
                <tr>
                    <td>Perte de connectivité (retard alerte)</td>
                    <td>Critique</td>
                    <td>Occasionnelle</td>
                    <td class="risk-high">Élevé</td>
                </tr>
                <tr>
                    <td>Violation confidentialité (Cyber)</td>
                    <td>Majeure</td>
                    <td>Très rare</td>
                    <td class="risk-med">Moyen</td>
                </tr>
            </tbody>
        </table>
    </div>

    <!-- Stress Test -->
    <div class="card">
        <h2>8.5 Stress test du dispositif</h2>
        <p>Trois scénarios de validation expérimentale :</p>
        <div style="display: flex; gap: 10px;">
            <div class="card" style="flex: 1; border-color: var(--success);">
                <strong>Scénario A</strong><br>Patient immobile (Nominal)
            </div>
            <div class="card" style="flex: 1; border-color: #e3b341;">
                <strong>Scénario B</strong><br>Mouvement brusque / Retrait
            </div>
            <div class="card" style="flex: 1; border-color: var(--danger);">
                <strong>Scénario C</strong><br>Perte réseau (3s)
            </div>
        </div>
    </div>

    <!-- Questions d'Analyse -->
    <div class="card">
        <h2>8.7 Questions d'analyse</h2>
        <div class="question-box" style="background: #1c2128; padding: 15px; border-radius: 4px;">
            <p><strong>Q1.</strong> Justifiez la classe MDR de votre dispositif.</p>
            <p><strong>Q2.</strong> Identifiez 5 risques majeurs et leur matrice G/P.</p>
            <p><strong>Q3.</strong> Proposez 3 mesures de réduction (Ex: redondance, auto-test, HTTPS).</p>
        </div>
    </div>

    <!-- Synthèse Attendue -->
    <div class="card" style="border-left: 5px solid var(--accent-blue);">
        <h2>8.9 Synthèse attendue</h2>
        <p>Le livrable doit inclure la justification réglementaire, la matrice de risque complétée, et le plan de cybersécurité (TLS/HTTPS).</p>
    </div>
</div>

</body>
</html>