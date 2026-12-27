""" 19. Buffer Block Allocation (// and %): A security tool writes log data in fixed chunks of 64 bytes. Given a log message of 500 bytes, use floor division (//) to calculate how many full 64-byte blocks are filled, and use the modulus operator (%) to find how many leftover bytes remain. """

DATA_LOG_BYTES = 64
log_message_bytes = 500

full_bytes_filled = log_message_bytes // DATA_LOG_BYTES
leftover_bytes = log_message_bytes % DATA_LOG_BYTES

print(f"After analyzing {log_message_bytes} bytes of logs, {full_bytes_filled} full bytes are filled in the {DATA_LOG_BYTES} byte system and there are {leftover_bytes} leftover bytes unassigned")