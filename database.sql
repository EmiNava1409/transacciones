USE login_mvc;

CREATE TABLE IF NOT EXISTS cuentas (
    id INT PRIMARY KEY,
    titular VARCHAR(50),
    saldo DECIMAL(10,2)
);

SELECT * FROM cuentas;