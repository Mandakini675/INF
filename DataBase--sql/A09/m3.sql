use library_management;

--Create an Authors table:

CREATE TABLE if NOT exists author(
    author_id int PRIMARY KEY AUTO_INCREMENT,
    author_name VARCHAR(30) not null UNIQUE
    
);

--Create a Books table:
CREATE TABLE if NOT exists book(
    book_id int PRIMARY KEY AUTO_INCREMENT,
    book_title VARCHAR(40) not NULL unique ,
    author_id int,

    constraint fk_book_author
    FOREIGN KEY (author_id)
    REFERENCES author(author_id)
    on DELETE SET NULL
);

INSERT IGNORE INTO author (author_name)
VALUES
('J.K. Rowling'),
('Chetan Bhagat'),
('R.K. Narayan');

INSERT IGNORE INTO book (book_title, author_id)
VALUES
('Harry Potter and the Philosopher Stone', 1),
('Harry Potter and the Chamber of Secrets', 1),
('Five Point Someone', 2),
('The 3 Mistakes of My Life', 2),
('Malgudi Days', 3);

SELECT * FROM author;
SELECT * FROM book;


-- Delete an author and verify that their books remain in the Books table with AuthorID set to NULL.

DELETE from author 
where author_id=1;

--update author of a book to new author
INSERT INTO author(author_name)
VALUES('Ruskin Bond');

update book
Set author_id=4
WHERE book_id=1;

update book
Set book_title = 'the Philosopher Stone'
WHERE author_id=1;