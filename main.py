# main.py

from dictionary_generator import generate_dictionary, save_wordlist
from strength_analyzer import calculate_entropy, strength_rating
from hash_module import generate_sha256, generate_sha512_shadow, verify_sha512_shadow
from attack_simulator import dictionary_attack_sha256, brute_force_sha256
from report_generator import generate_report


def main():
    print("=== Password Security Toolkit ===")

    while True:
        print("\n1. Generate Dictionary")
        print("2. Analyze Password Strength")
        print("3. Generate SHA256 Hash")
        print("4. Generate SHA512 Shadow Hash")
        print("5. Dictionary Attack (SHA256)")
        print("6. Brute Force Attack (SHA256)")
        print("7. Exit")

        choice = input("Select option: ")

        if choice == "1":
            base_words = input("Enter base words (comma separated): ").split(",")
            years = input("Enter years (comma separated): ").split(",")
            numbers = input("Enter numbers (comma separated): ").split(",")

            wordlist = generate_dictionary(base_words, years, numbers)
            save_wordlist(wordlist)

        elif choice == "2":
            password = input("Enter password: ")
            entropy = calculate_entropy(password)
            rating = strength_rating(entropy)
            print(f"Entropy: {entropy} bits")
            print(f"Strength: {rating}")

        elif choice == "3":
            password = input("Enter password: ")
            print("SHA256:", generate_sha256(password))

        elif choice == "4":
            password = input("Enter password: ")
            print("SHA512 Shadow:", generate_sha512_shadow(password))

        elif choice == "5":
            hash_value = input("Enter SHA256 hash: ")

            try:
                with open("wordlist.txt", "r") as f:
                    wordlist = f.read().splitlines()
            except FileNotFoundError:
                print("Wordlist not found! Generate dictionary first.")
                continue

            result, time_taken = dictionary_attack_sha256(hash_value, wordlist)

            if result:
                print(f"[+] Password found: {result}")
                print(f"Time taken: {time_taken} seconds")
            else:
                print("[-] Password not found.")

        elif choice == "6":
            hash_value = input("Enter SHA256 hash: ")
            result, time_taken = brute_force_sha256(hash_value)

            if result:
                print(f"[+] Password found: {result}")
                print(f"Time taken: {time_taken} seconds")
            else:
                print("[-] Password not found.")

        elif choice == "7":
            print("Exiting...")
            break

        else:
            print("Invalid option!")


if __name__ == "__main__":
    main()