import os
from google import genai
from google.genai import types

def generate_newspaper_edition(categorized_news, user_profile):
    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
    
    chapters = []
    for category, articles in categorized_news.items():
        if not articles:
            continue
            
        articles_blob = "\n\n".join(
            [f"Başlık: {a['title']}\nÖzet: {a['content']}\nKaynak: {a['link']}" for a in articles]
        )
        
        prompt = f"""
        Sen kişisel bir baş editörsün. Okuyucunun profili ve ilgi alanları:
        {user_profile['interests']}
        Yazım tonu: {user_profile['tone']}
        
        Aşağıda '{category}' kategorisinden son 24 saatin ham haberleri var.
        Görevlerin:
        1. Sadece okuyucunun ilgi alanlarıyla yüksek düzeyde örtüşen en önemli 3 ila 5 haberi seç. Alakasızları ele.
        2. Seçtiğin haberleri derinlemesine ama öz bir şekilde Türkçe olarak yeniden kaleme al.
        3. Çıktıyı SADECE geçerli HTML gövdesi olarak ver (<h2>Haber Başlığı</h2>, <p>Analiz ve özet...</p>, <small>Kaynak</small> etiketlerini kullan). Markdown kullanma.

        Ham Haberler:
        {articles_blob}
        """
        
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
            config=types.GenerateContentConfig(temperature=0.3)
        )
        
        chapters.append({
            "title": category,
            "html_content": response.text
        })
        
    return chapters
