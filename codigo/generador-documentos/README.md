# Generador de documentos

Convierte una lista de observaciones en un documento de Word por persona, con número correlativo. Muestra la técnica que uso en el trabajo, pero está escrito desde cero: no contiene código, plantillas ni datos de ningún empleador.

## Lo interesante

Los nombres casi nunca coinciden entre dos listas. Este programa reconoce a la misma persona aunque cambien las tildes, el orden de los apellidos o haya una errata:

| En la lista | En el directorio | Resultado |
|---|---|---|
| Prueba Demo Ana Lucía | ANA LUCIA PRUEBA DEMO | Se acepta |
| BRUNO EJENPLO FICTICIO | BRUNO EJEMPLO FICTICIO | Se acepta |
| Persona Que No Existe | | Se marca para revisar |

Si dos personas se parecen igual, no elige. Tampoco sobrescribe documentos que ya existen.

## Uso

```bash
python test_generar.py
python generar.py ejemplo/observaciones.csv ejemplo/directorio.csv salida 1
```

## Límites

Compara cada nombre con todo el directorio. Va bien con unos miles de personas; para más, conviene `rapidfuzz`.
