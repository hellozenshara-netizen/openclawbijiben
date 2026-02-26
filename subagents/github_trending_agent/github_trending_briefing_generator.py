import requests
from bs4 import BeautifulSoup

def get_trending():
    url = "https://github.com/trending"
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        
        repos = []
        for article in soup.find_all('article', class_='Box-row'):
            h2 = article.find('h2', class_='h3 lh-condensed')
            if not h2: continue
            
            a_tag = h2.find('a')
            if not a_tag: continue
            
            repo_path = a_tag.get('href', '').strip('/')
            repo_parts = repo_path.split('/')
            author = repo_parts[0] if len(repo_parts) > 0 else ''
            name = repo_parts[1] if len(repo_parts) > 1 else ''
            
            p_tag = article.find('p', class_='col-9 color-fg-muted my-1 pr-4')
            description = p_tag.text.strip() if p_tag else ''
            
            # Find the div with the stars, lang, etc.
            div_f6 = article.find('div', class_='f6 color-fg-muted mt-2')
            
            lang_span = div_f6.find('span', itemprop='programmingLanguage') if div_f6 else None
            language = lang_span.text.strip() if lang_span else ''
            
            # Stars (first Link or span with octicon-star)
            stars_element = article.find('a', href=f'/{repo_path}/stargazers')
            stars = stars_element.text.strip().replace(',', '') if stars_element else '0'
            
            # Today's stars
            today_stars = '0'
            span_today = div_f6.find('span', class_='d-inline-block float-sm-right') if div_f6 else None
            if span_today and 'stars today' in span_today.text:
                today_stars = span_today.text.strip().split()[0].replace(',', '')
                
            repos.append({
                'author': author,
                'name': name,
                'description': description,
                'language': language,
                'stars': stars,
                'currentPeriodStars': today_stars,
                'url': f"https://github.com/{repo_path}"
            })
            if len(repos) >= 10:
                break
        return repos
    except Exception as e:
        return str(e)

if __name__ == "__main__":
    data = get_trending()
    briefing = "Today's GitHub Trending Repositories:\n\n"
    if isinstance(data, list):
        if not data:
            briefing += "No trending repositories found (parsing error or parsing changed).\n"
        else:
            for i, repo in enumerate(data):
                briefing += f"{i+1}. {repo.get('author')}/{repo.get('name')}\n"
                briefing += f"   Description: {repo.get('description')}\n"
                briefing += f"   Language: {repo.get('language')}\n"
                briefing += f"   Total Stars: {repo.get('stars')} (+{repo.get('currentPeriodStars')} today)\n"
                briefing += f"   URL: {repo.get('url')}\n\n"
    else:
        briefing += "Failed to fetch trending repositories.\n"
        briefing += str(data)
    
    print(briefing)