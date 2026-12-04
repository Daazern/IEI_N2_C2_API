USE iei_n2_c2_api;

CREATE USER 'iei_n2_c2_api'@'localhost' IDENTIFIED BY 'iein2c2api';

GRANT ALL PRIVILEGES ON iei_n2_c2_api.* TO 'iei_n2_c2_api'@'localhost';

FLUSH PRIVILEGES;