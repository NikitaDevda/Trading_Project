import asyncio
from app.routers.webhook import process_pr_review

async def test():
    pr_data = {
        "pr_number":      10,
        "pr_title":       "Add user module",
        "pr_url":         "https://github.com/NikitaDevda/Trading_Project/pull/10",
        "pr_author":      "NikitaDevda",
        "repo_full_name": "NikitaDevda/Trading_Project",
        "head_sha":       "sha_unique_abc123",  # same SHA
        "diff_url":       "https://github.com/NikitaDevda/Trading_Project/pull/10.diff",
    }

    print("="*50)
    print("Test 1 — Pehli baar review (hona chahiye)")
    print("="*50)
    await process_pr_review(pr_data)

    print("\n" + "="*50)
    print("Test 2 — Same PR same commit (skip hona chahiye)")
    print("="*50)
    await process_pr_review(pr_data)

    print("\n" + "="*50)
    print("Test 3 — Same PR naya commit (hona chahiye)")
    print("="*50)
    pr_data["head_sha"] = "sha_new_commit_xyz789"  # naya SHA
    await process_pr_review(pr_data)

asyncio.run(test())
