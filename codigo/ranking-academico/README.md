# Ranking académico con ELO, Glicko-2 y TrueSkill

Tres sistemas de rating escritos desde cero. En la demostración, cada curso es un torneo y los estudiantes se comparan por su nota. Es una versión nueva de la idea de mi [tesis](../../proyectos/tesis-ranking-academico.md), con datos simulados.

## Por qué no basta el promedio

Un 12 en un curso difícil puede valer más que un 15 en uno fácil. El promedio no lo distingue; comparar a cada estudiante con su propio grupo, sí.

La simulación crea 200 estudiantes con una habilidad conocida y 40 cursos de distinta dificultad:

| Método | Spearman con la habilidad real | Acierto en el 20 % más bajo |
|---|---|---|
| Promedio simple | 0,865 | 65 % |
| ELO | 0,918 | 78 % |
| Glicko-2 | 0,920 | 75 % |
| TrueSkill | 0,913 | 70 % |

La repetí con otras seis semillas. Glicko-2 superó al promedio en las siete, por entre 0,001 y 0,055. ELO lo superó en seis y TrueSkill, también en seis. La mejora existe, pero es moderada.

## Uso

```bash
python ratings.py   # comprueba los algoritmos con valores publicados
python demo.py      # repite la tabla
```

`ratings.py` se compara con el ejemplo numérico del documento de Glickman y con los valores por defecto de la librería `trueskill`.

## Límites

La simulación favorece a los ratings porque la dificultad varía mucho entre cursos. Al repetirla con cursos de igual dificultad, el promedio simple quedó primero en las tres semillas probadas.

Referencias: Elo (1978), *The Rating of Chessplayers*; Glickman (2012), *Example of the Glicko-2 system*; Herbrich, Minka y Graepel (2006), *TrueSkill: A Bayesian Skill Rating System*.
