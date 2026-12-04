USE iei_n2_c2_api;

CREATE TABLE geos(
    id INTEGER AUTO_INCREMENT,
    lat DECIMAL(10,4) NOT NULL,
    lng DECIMAL(10,4) NOT NULL,

    CONSTRAINT pk_geos PRIMARY KEY (id)
) COMMENT = 'Tabla de geolocalizaciones de direcciones de usuarios de JSONPLACEHOLDER';

CREATE TABLE addresses(
    id INTEGER AUTO_INCREMENT,
    street VARCHAR(50) NOT NULL,
    suite VARCHAR(25) NOT NULL,
    city VARCHAR(50) NOT NULL,
    zipcode VARCHAR(20) NOT NULL,
    geo INTEGER NOT NULL,

    CONSTRAINT pk_addresses PRIMARY KEY (id),
    CONSTRAINT fk_addresses_geos FOREIGN KEY (geo) REFERENCES Geos(id)
) COMMENT = 'Tabla de direcciones de usuarios de JSONPLACEHOLDER';

CREATE TABLE companies(
    id INTEGER AUTO_INCREMENT,
    name VARCHAR(50) NOT NULL,
    catchPhrase VARCHAR(255) NOT NULL,
    bs TEXT NOT NULL,

    CONSTRAINT pk_companies PRIMARY KEY (id)
) COMMENT = 'Tabla de empresas donde trabajan usuarios de JSONPLACEHOLDER';

CREATE TABLE users(
    id INTEGER AUTO_INCREMENT,
    name VARCHAR(50) NOT NULL,
    username VARCHAR(25) NOT NULL,
    email VARCHAR(255) NOT NULL,
    address INTEGER NOT NULL,
    phone VARCHAR(15) NOT NULL,
    website VARCHAR(2048) NOT NULL,
    company INTEGER NOT NULL,

    CONSTRAINT pk_users PRIMARY KEY (id),
    CONSTRAINT fk_users_addresses FOREIGN KEY (address) REFERENCES addresses(id),
    CONSTRAINT fk_users_companies FOREIGN KEY (company) REFERENCES companies(id)
) COMMENT = 'Tabla de usuarios de JSONPLACEHOLDER';

CREATE TABLE posts(
    id INTEGER AUTO_INCREMENT,
    title VARCHAR(50) NOT NULL,
    body TEXT NOT NULL,
    userId INTEGER NOT NULL,

    CONSTRAINT pk_posts PRIMARY KEY (id),
    CONSTRAINT fk_posts_users FOREIGN KEY (userId) REFERENCES users(id)
) COMMENT = 'Tabla de publicaciones de usuarios de JSONPLACEHOLDER';

CREATE TABLE comments(
    id INTEGER AUTO_INCREMENT,
    name VARCHAR(50) NOT NULL,
    email VARCHAR(255) NOT NULL,
    body TEXT NOT NULL,
    postId INTEGER NOT NULL,

    CONSTRAINT pk_comments PRIMARY KEY (id),
    CONSTRAINT fk_comments_posts FOREIGN KEY (postId) REFERENCES posts(id)
) COMMENT = 'Tabla de comentarios de publicaciones de JSONPLACEHOLDER';

CREATE TABLE albums(
    id INTEGER AUTO_INCREMENT,
    title VARCHAR(50) NOT NULL,
    userId INTEGER NOT NULL,

    CONSTRAINT pk_albums PRIMARY KEY (id),
    CONSTRAINT fk_albums_users FOREIGN KEY (userId) REFERENCES users(id)
) COMMENT = 'Tabla de álbumes contenedores de fotos de JSONPLACEHOLDER';

CREATE TABLE photos(
    id INTEGER AUTO_INCREMENT,
    title VARCHAR(50) NOT NULL,
    url VARCHAR(2048) NOT NULL,
    thumbnailUrl VARCHAR(2048) NOT NULL,
    albumId INTEGER NOT NULL,

    CONSTRAINT pk_photos PRIMARY KEY (id),
    CONSTRAINT fk_photos_albums FOREIGN KEY (albumId) REFERENCES albums(id)
) COMMENT = 'Tabla de fotografías pertenecientes a álbumes de JSONPLACEHOLDER';

CREATE TABLE todos(
    id INTEGER AUTO_INCREMENT,
    title VARCHAR(50) NOT NULL,
    completed TINYINT NOT NULL,

    CONSTRAINT pk_todos PRIMARY KEY (id)
) COMMENT = 'Tabla de lista de tareas por hacer asociadas a usuarios de JSONPLACEHOLDER';