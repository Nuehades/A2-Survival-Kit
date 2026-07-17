-- survival_kit/init.sql
-- Setting up survival database

CREATE TABLE IF NOT EXISTS survival_items (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    description TEXT,
    category VARCHAR(100),
    quantity INTEGER DEFAULT 1,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Essential survival items to start with
INSERT INTO survival_items (name, description, category, quantity) VALUES 
    ('Water Filter', 'Portable water purification system', 'Water', 2),
    ('First Aid Kit', 'Complete medical emergency kit', 'Medical', 1),
    ('Multi-tool', '15-in-1 survival tool', 'Tools', 1),
    ('Emergency Blanket', 'Thermal blanket for extreme conditions', 'Shelter', 3),
    ('Fire Starter', 'Waterproof fire starting kit', 'Fire', 2)
ON CONFLICT DO NOTHING;

-- Index for faster survival searches
CREATE INDEX IF NOT EXISTS idx_survival_items_name ON survival_items(name);
CREATE INDEX IF NOT EXISTS idx_survival_items_category ON survival_items(category);

-- For EXPLAIN ANALYZE demonstration
COMMENT ON TABLE survival_items IS 'Your survival gear inventory';