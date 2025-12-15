# If you dont have just, just install it: uv tool install rust-just

# Generate the ics file based on settings.py
run:
    ./generate_afval_ical.py
    echo 'ics file generated'
# Run tests
test:
    ./test_generate_afvalschema.py
# Generate and then analyze ics file and print all events for a specific year
debug YEAR: run
    ./debug_calendar.py {{YEAR}}

