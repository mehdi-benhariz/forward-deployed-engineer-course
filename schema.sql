CREATE TABLE IF NOT EXISTS orders (
    order_id     integer PRIMARY KEY,
    order_date   date NOT NULL,
    customer     text,
    email        text,
    item         text NOT NULL,
    quantity     integer NOT NULL CHECK (quantity > 0),
    total_gbp    numeric(10, 2) NOT NULL CHECK (total_gbp >= 0),
    status       text NOT NULL CHECK (status IN ('Processing', 'Shipped', 'Delivered')),
    delivered_on date CHECK (delivered_on >= order_date)
);

-- Anything a person needs to look at. We never guess and we never drop a row in silence.
CREATE TABLE IF NOT EXISTS data_issues (
    source  text NOT NULL,
    row_ref text NOT NULL,
    problem text NOT NULL
);
