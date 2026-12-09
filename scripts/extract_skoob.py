# %%
# pip install pyskoob

# %%
import csv
import time
import yaml
from pyskoob import SkoobClient
from pyskoob.models.enums import BookcaseOption  

# %%
# Get Credentials from YAML
with open("../../credentials.yaml", "r", encoding="utf-8") as f:
    creds = yaml.safe_load(f)

EMAIL = creds["skoob"]["username"]
PASSWORD = creds["skoob"]["password"]

# %%
def extract_full_shelf():
    all_books = []
    
    with SkoobClient() as client:
        # 1. Login
        print("Login in...")
        my_profile = client.auth.login(email=EMAIL, password=PASSWORD)
        user_id = my_profile.id
        print(f"Login OK. User ID: {user_id}")

        # 2. Define categories
        # READ, READING, WANT_TO_READ, etc.
        categories = [
            BookcaseOption.READ,       
            BookcaseOption.READING,   
            BookcaseOption.WANT_TO_READ 
        ]

        for category in categories:
            print(f"\nSearching category: {category}")
            page = 1
            
            while True:
                try:
                    # 3. Search in a page of the actual category
                    search_result = client.users.get_bookcase(
                        user_id=user_id,
                        bookcase_option=category,
                        page=page
                    )
                    
                    # When there are no more results, exit loop
                    if not search_result.results:
                        print(f"  End of category {category} on page {page-1}.")
                        break
                    
                    print(f"  Page {page}: {len(search_result.results)} books found.")
                    
                    # 4. Adding books to the general list
                    for item in search_result.results:
                        all_books.append({
                            "title": getattr(item, "title", ""),
                            "author": getattr(item, "author", ""),
                            "category": str(category),
                            "status": getattr(item, "reading_status", ""),
                            "rating": getattr(item, "rating", ""),
                            "isbn": getattr(item, "isbn", ""),
                        })
                    
                    page += 1
                    time.sleep(20)  

                except Exception as e:
                    print(f"  Error on page {page} from category {category}: {e}")
                    break

    # 5. Save on a CSV
    if all_books:
        file_name = "skoob_complete.csv"
        with open(file_name, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=all_books[0].keys())
            writer.writeheader()
            writer.writerows(all_books)
        print(f"\n✅ Exportação concluída: {len(all_books)} livros salvos em {file_name}")
    else:
        print("\n❌ No book was collected.")

if __name__ == "__main__":
    extract_full_shelf()

# %%
