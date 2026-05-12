-- Create a sequence and set it as the default for customerNumber
-- This makes it behave like a SERIAL column
CREATE SEQUENCE IF NOT EXISTS customers_customerNumber_seq START WITH 497;
ALTER TABLE customers ALTER COLUMN "customerNumber" SET DEFAULT nextval('customers_customerNumber_seq');
-- Ensure the sequence is owned by the column so it gets dropped with it
ALTER SEQUENCE customers_customerNumber_seq OWNED BY customers."customerNumber";
