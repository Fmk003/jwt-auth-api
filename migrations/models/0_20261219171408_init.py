from tortoise import BaseDBAsyncClient

RUN_IN_TRANSACTION = True


async def upgrade(db: BaseDBAsyncClient) -> str:
    return """
        CREATE TABLE IF NOT EXISTS `jwt_users` (
    `id` INT NOT NULL PRIMARY KEY AUTO_INCREMENT,
    `username` VARCHAR(50) NOT NULL UNIQUE,
    `password_hash` VARCHAR(200) NOT NULL
) CHARACTER SET utf8mb4;
CREATE TABLE IF NOT EXISTS `aerich` (
    `id` INT NOT NULL PRIMARY KEY AUTO_INCREMENT,
    `version` VARCHAR(255) NOT NULL,
    `app` VARCHAR(100) NOT NULL,
    `content` JSON NOT NULL
) CHARACTER SET utf8mb4;"""


async def downgrade(db: BaseDBAsyncClient) -> str:
    return """
        """


MODELS_STATE = (
    "eJztlW9v0zAQxr9KlVdDAtSGhk286yoQIGilrSAkhCwncRNTx87iC9209bvjc9I5TdqqlR"
    "B/Kt4lzz1n3/3au9x7mYqZ0M8/aVZ4r3r3nqQZMw8b+tOeR/PcqSgADYU1fl8CKY3LqjTU"
    "UNAITGBOhWZGipmOCp4DV9KoshQCRRUZI5eJk0rJb0pGQCUMUlvM129G5jJmt0yvX/MFmX"
    "Mm4o1aeYx3W53AXW61dxLeWCPeFpJIiTKTzpzfQarko5tLQDVhkhUUGB4PRYnlY3V1q+uO"
    "qkqdpSqxkROzOS0FNNoNidM8QibTGbl+PSPEOwJQpCTCNaVq232CJTzzB8Pz4cWLl8MLY7"
    "FlPirnq+pqB6ZKtHgmM29l4xRo5bCMHVT8Te1zB+04pcV2ts2cFmFTepvwmuffizijt0Qw"
    "mUBqXoP+Hp6fR1fjt6Ors6D/BC9UZgiq8ZjUEd+GELlDnFOtl6qISUp1egznTuKvgb0WHG"
    "03xL8dt98/hLdx7QRuY6sVro35ovEfRyGk0WJJDcFORPlql7cbyvysrVBJE8sOm8QO6k06"
    "YgWP0m07to7s3bLUef6v2FNZsT/MVxNLOmLyGymnOPNBcMjMB8HumcfY5pbFoTqCcG0/Qb"
    "qDgzbqYM9GHfQ73zBzI7BqtDcJv7+eTrYTbqS0KMc8gt5DT3Dd2RX/AO09cBEGnpxpfSOa"
    "TM8+jr60cY8/TC8tHKUhKewp9oDLP/0xW/0EVjfgXQ=="
)
