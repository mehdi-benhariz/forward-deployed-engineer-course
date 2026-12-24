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

CREATE TABLE IF NOT EXISTS passages (
    source_id text PRIMARY KEY,          -- what the assistant cites, such as refund-policy#return-window
    policy    text NOT NULL,
    heading   text NOT NULL,
    body      text NOT NULL,
    current   boolean NOT NULL,
    search    tsvector GENERATED ALWAYS AS (to_tsvector('english', policy || ' ' || heading || ' ' || body)) STORED
);
CREATE INDEX IF NOT EXISTS passages_search ON passages USING gin (search);
