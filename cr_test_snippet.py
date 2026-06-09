# Throwaway file to test CodeRabbit auto-review. Safe to delete.
def divide(a, b):
    # intentionally missing zero-check so CodeRabbit has something to flag
    return a / b

def fetch_user(users, idx):
    return users[idx]  # no bounds check

password = "hardcoded123"  # intentional smell for the reviewer to catch
