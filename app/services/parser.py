import aiohttp
from bs4 import BeautifulSoup
import asyncio
import json

async def parse_info_org():
    url = "https://5000849-ca90572.twc1.net/organization/"
    links = set()
    data = dict()
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            html = await response.text()
            bs4 = BeautifulSoup(html, "html.parser")

    
    links_div = bs4.find_all("div", class_=["organ-wrapper", "registered"])
    for link in links_div:
        tag_a = link.find("a")
        links.add(tag_a.get("href"))

    
    async with aiohttp.ClientSession() as session:

        for ur in links:
            async with session.get(ur) as response:
                html = await response.text()
                bs4 = BeautifulSoup(html, "html.parser")
            
            name = bs4.find("h1", class_="splash-breaf-header")
            decription = bs4.find("h5", class_="splash-breaf-description")
            checkmark_info = bs4.find_all("div", class_ = "checkmark-info")
            gen_dir = bs4.find("h5", class_ ="splash-leader-initials")
            

            data[name.text] = {
                "general_director": gen_dir.text if gen_dir else "",
                "legal_info":" ".join([checkmark.text for checkmark in checkmark_info]),
                "decription": decription.text,
                "link": ur
                }
            
    with open("organization_data.json", "w", encoding="utf-8") as f:
        f.write(json.dumps(data, ensure_ascii=False, indent=4))
            



    


if __name__ == "__main__":
    asyncio.run(parse_info_org())