CREATE schema ICDP;

CREATE TABLE customers(
	id_customer int PRIMARY KEY AUTO_INCREMENT,
    first_name varchar(50) NOT NULL,
    last_name varchar(50) NOT NULL,
    mail varchar(255) NOT NULL UNIQUE,
    phone_number VARCHAR(25) NOT NULL UNIQUE,
    address varchar(50) NOT NULL,
    city varchar(50) NOT NULL,
    suburb varchar(50),
    age int NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    
CREATE TABLE transactions (
	id_transaction int PRIMARY KEY AUTO_INCREMENT,
    id_customer int,
    transaction_date DATETIME NOT NULL,
    payment_method varchar(50),
    total_amount DECIMAL(10,2) NOT NULL,
    FOREIGN KEY (id_customer) REFERENCES customers(id_customer) ON DELETE CASCADE
    );
    
    