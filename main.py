from facebook.profile_to_post_id import make_post_request, make_get_request, post_id_finder
from facebook.post_comments_fetcher import comments_fetcher

def main():
    profile_id = input("👤 Enter Facebook profile_id: ").strip()

    print("\n📤 Updating profile...")
    make_post_request(profile_id)

    print("📥 Fetching post IDs...")
    post_ids = post_id_finder(profile_id)
    print(f"✅ Found {len(post_ids)} posts.\n")

    print("💬 Fetching comments...")
    comments_fetcher(post_ids, profile_id)

if __name__ == "__main__":
    main()