CREATE TABLE article (
    article_id INTEGER PRIMARY KEY,
    title TEXT NOT NULL CHECK (length(trim(title)) > 0)
);

CREATE TABLE article_content (
    article_id INTEGER PRIMARY KEY REFERENCES article (article_id),
    body TEXT NOT NULL CHECK (length(trim(body)) > 0)
);
