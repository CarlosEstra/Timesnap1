-- Crea los puestos requeridos por la asignación de servomotores.
-- No cambia automáticamente el puesto de ningún empleado.
INSERT INTO puestos (id_puestos, nombre_puestos)
SELECT CAST(COALESCE(MAX(CAST(id_puestos AS UNSIGNED)), 0) + 1 AS CHAR), 'Bodega'
FROM puestos
WHERE NOT EXISTS (SELECT 1 FROM puestos WHERE LOWER(nombre_puestos) = 'bodega');

INSERT INTO puestos (id_puestos, nombre_puestos)
SELECT CAST(COALESCE(MAX(CAST(id_puestos AS UNSIGNED)), 0) + 1 AS CHAR), 'Barrendero'
FROM puestos
WHERE NOT EXISTS (SELECT 1 FROM puestos WHERE LOWER(nombre_puestos) IN ('barrendero', 'intendente'));

-- Asignación física: Barrendero D9 | Bodega D10 | Administrador D11
