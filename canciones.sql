-- canciones.sql: base de datos de las canciones del reproductor
-- Top 50 de México en Spotify, con IDs revueltos y tres canciones llamadas "Callaita".
-- La duración está en segundos.

DROP TABLE IF EXISTS canciones;

CREATE TABLE canciones (
    id       INTEGER PRIMARY KEY,
    nombre   TEXT    NOT NULL,
    artista  TEXT    NOT NULL,
    album    TEXT    NOT NULL,
    genero   TEXT    NOT NULL,
    duracion INTEGER NOT NULL CHECK (duracion > 0)
);

INSERT INTO canciones (id, nombre, artista, album, genero, duracion) VALUES
    (42, 'Suzuki', 'Fuerza Regida', 'GTAVI: The Album', 'Regional Mexicano', 111),
    (17, 'Olimpo', 'Neton Vega, Fuerza Regida', 'Olimpo', 'Regional Mexicano', 149),
    (88, 'ATRAVESAO', 'Rey Quinto, Peso Pluma', 'ATRAVESAO', 'Regional Mexicano', 180),
    (11, 'BbY WOW', 'KAROL G, Judeline, rusowsky', 'BbY WOW', 'Pop Latino', 225),
    (101, 'Callaita', 'Bad Bunny, Tainy', 'Callaita', 'Reggaeton', 250),
    (63, 'King of Watches', 'Omar Camacho', 'King of Watches', 'Regional Mexicano', 147),
    (29, 'OLIVIA LA FLAKA', 'Natanael Cano, Tito Double P, Victor Mendivil, Ovi', 'OLIVIA LA FLAKA', 'Regional Mexicano', 336),
    (95, 'Ayúdame', 'LOS DOS DE TAMAULIPAS', 'Ayúdame', 'Regional Mexicano', 161),
    (5, 'RIKI', 'Neton Vega', 'RIKI', 'Regional Mexicano', 183),
    (74, 'Nalguita y Teta', 'Neton Vega', 'Nalguita y Teta', 'Regional Mexicano', 187),
    (36, 'Pvta Luna', 'Neton Vega', 'Pvta Luna', 'Regional Mexicano', 198),
    (102, 'Callaita', 'Bad Bunny, Tainy', 'Callaita', 'Reggaeton', 250),
    (51, 'DEMENCIA', 'Junior H, Gael Valenzuela', 'DEMENCIA', 'Regional Mexicano', 221),
    (83, 'Dandy Hats', 'El Rabbanito', 'Dandy Hats', 'Regional Mexicano', 170),
    (19, 'Todo Lo Fue', 'Lenin Ramírez', 'Todo Lo Fue', 'Regional Mexicano', 192),
    (68, 'caperuza', 'Fuerza Regida', 'caperuza', 'Regional Mexicano', 179),
    (24, 'Volveré A Amar', 'Valentín Elizalde', 'Volveré A Amar', 'Banda', 230),
    (91, 'Cuando No Era Cantante RMX - Remix', 'El Bogueto, Anuel AA, Fuerza Regida, Yung Beef', 'Remix', 'Reggaeton', 327),
    (3, 'TU SANCHO', 'Fuerza Regida', 'TU SANCHO', 'Regional Mexicano', 177),
    (57, 'La Formula', 'El Rabbanito', 'La Formula', 'Regional Mexicano', 158),
    (79, 'Amanece', 'Anuel AA, Haze', 'Amanece', 'Reggaeton', 190),
    (103, 'Callaita', 'Bad Bunny, Tainy', 'Callaita', 'Reggaeton', 250),
    (46, 'Mar Azul', 'Natanael Cano', 'Mar Azul', 'Regional Mexicano', 221),
    (14, 'MAÑA', 'Clave Especial', 'MAÑA', 'Regional Mexicano', 121),
    (61, 'Polvo Rosita', 'Lenin Ramírez', 'Polvo Rosita', 'Regional Mexicano', 159),
    (98, 'El Final De Nuestra Historia', 'La Arrolladora Banda El Limón De Rene Camacho', 'El Final De Nuestra Historia', 'Banda', 195),
    (32, 'EXCESOS', 'Fuerza Regida', 'EXCESOS', 'Regional Mexicano', 187),
    (71, 'Tus Mentiras - En Vivo', 'Moy Bobadilla', 'Tus Mentiras - En Vivo', 'Regional Mexicano', 280),
    (8, 'Niña Mafia', 'Victor Mendivil', 'Niña Mafia', 'Regional Mexicano', 219),
    (54, 'Te Estoy Correteando', 'LATIN MAFIA, Fred again..', 'Te Estoy Correteando', 'Alternativo', 193),
    (86, 'Ya Borracho', 'Herencia De Grandes', 'Ya Borracho', 'Regional Mexicano', 158),
    (22, 'FES', 'Victor Mendivil, Omar Camacho', 'FES', 'Regional Mexicano', 183),
    (65, 'COQUETA', 'Fuerza Regida, Grupo Frontera', 'COQUETA', 'Regional Mexicano', 241),
    (39, 'INCREIBLE', 'Rey Quinto, Tito Double P', 'INCREIBLE', 'Regional Mexicano', 165),
    (77, 'Amor', 'Emmanuel Cortes', 'Amor', 'Regional Mexicano', 199),
    (12, 'QUE ONDA', 'Calle 24, Chino Pacas, Fuerza Regida', 'QUE ONDA', 'Regional Mexicano', 191),
    (44, '4x4', 'Omar Camacho, Victor Mendivil, Angel Almaguer, $HUPE', '4x4', 'Regional Mexicano', 288),
    (27, 'La Magia de Conectar', 'Eden Muñoz', 'La Magia de Conectar', 'Regional Mexicano', 160),
    (58, 'SUPERESTRELLA', 'Aitana', 'SUPERESTRELLA', 'Pop', 183),
    (31, 'Tiroteo - Remix', 'Marc Seguí, Rauw Alejandro, Pol Granch', 'Tiroteo - Remix', 'Pop Latino', 321),
    (66, 'Me Rehúso', 'Danny Ocean', '54+1', 'Pop Latino', 205),
    (13, 'Desvelado', 'Bobby Pulido', 'Desvelado', 'Regional Mexicano', 221),
    (49, 'La Ciudad del Sol', 'Omar Camacho, Oscar Maydon', 'La Ciudad del Sol', 'Regional Mexicano', 206),
    (72, 'FREESTYLE', 'Hermanos Espinoza', 'FREESTYLE', 'Regional Mexicano', 336),
    (26, 'Oye Mi Amor - 2019 Remasterizado', 'Maná', 'Dónde Jugarán Los Niños?', 'Rock en Español', 273);
