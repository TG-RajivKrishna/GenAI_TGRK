import asyncio
from playwright.async_api import async_playwright

async def run():
    async with async_playwright() as p:
        # Launch the browser (set headless=False to see the browser window)
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()
        
        # Go to the website
        await page.goto("https://www.briteengineers.com", timeout=60000)
        await page.wait_for_load_state("networkidle")
        
        # Extract all visible text from the body
        content = await page.inner_text("body")
        
        # Save the extracted content into a text file
        with open("brite_info.txt", "w", encoding="utf-8") as f:
            f.write(content)
        
        print("✅ Information extracted and saved to brite_info.txt")
        
        await browser.close()

# Run the script
asyncio.run(run())
