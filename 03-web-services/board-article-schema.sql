-- MySQL: article metadata and body, following the original board exercise.
-- Run in a separate lab schema.

CREATE TABLE article (
    article_no INT AUTO_INCREMENT PRIMARY KEY,
    writer_id VARCHAR(50) NOT NULL,
    writer_name VARCHAR(50) NOT NULL,
    title VARCHAR(255) NOT NULL,
    regdate DATETIME NOT NULL,
    moddate DATETIME NOT NULL,
    read_cnt INT NOT NULL DEFAULT 0
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE article_content (
    article_no INT PRIMARY KEY,
    content TEXT NOT NULL,
    FOREIGN KEY (article_no) REFERENCES article (article_no)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
