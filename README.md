# Asteroid · Orage orbital

![Écran de lancement](preview.png)

Avec Python 3.13 et uv, lance `uv run main.py`. Avec Pygame 2.6.1 déjà installé, utilise `python main.py`.

| Touche | Action |
| --- | --- |
| Entrée | Décoller ou rejouer |
| Q / D ou ← / → | Tourner |
| Z / S ou ↑ / ↓ | Avancer ou reculer |
| Espace maintenu | Tirer |
| Maj | Esquiver vers l’avant |
| P ou Échap | Mettre en pause ou reprendre |
| M | Couper ou réactiver les sons |

Tu disposes de trois vies. Le cercle turquoise indique que tu es temporairement invulnérable. La barre sous les vies se remplit en trois secondes avant la prochaine esquive. Traverse un bord pour réapparaître de l’autre côté.

Détruis un autre rocher en moins de deux secondes pour augmenter ton multiplicateur jusqu’à ×5. Les petits fragments rapportent le plus de points. Toutes les vingt secondes, le secteur change et la difficulté augmente progressivement jusqu’à un plafond.

## Pour explorer le code

- `Game` gère les états, les groupes de sprites et les collisions à 120 pas par seconde.
- `Player`, `Asteroid` et `Shot` héritent de `CircleShape`. Chaque objet gère son déplacement. Les fragments rejoignent les groupes du rocher parent.
- `AsteroidField` règle les apparitions. `art.py` dessine les sprites et le décor. Les sons sont synthétisés dans `main.py`.

Lance les tests sans écran ni carte son avec `uv run python -m unittest -v`.
