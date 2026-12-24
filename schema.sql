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

-- One row per question. Numbers and tool names only: never the question or the answer.
CREATE TABLE IF NOT EXISTS traces (
    id            bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    at            timestamptz NOT NULL DEFAULT now(),
    version       text NOT NULL,
    outcome       text NOT NULL,          -- ok, needs a person, or the error's name
    total_ms      integer NOT NULL,
    input_tokens  integer NOT NULL,
    output_tokens integer NOT NULL,
    steps         jsonb NOT NULL          -- [{"step": "model", "ms": 812, "failed": false}, ...]
);

-- The assistant logs in as this role. It can read these columns and nothing else.
DO $$ BEGIN
    CREATE ROLE assistant_reader LOGIN PASSWORD 'reader-local-only';
EXCEPTION WHEN duplicate_object THEN NULL;
END $$;
REVOKE ALL ON ALL TABLES IN SCHEMA public FROM assistant_reader;
GRANT SELECT (order_id, item, status, order_date, delivered_on) ON orders TO assistant_reader;
GRANT SELECT ON passages TO assistant_reader;
GRANT INSERT ON traces TO assistant_reader;      -- it can add a trace, but not read or change one
