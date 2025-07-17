from models import ReviewAnalysis



class RecommendationPrompts:


    SUMMARY_SYSTEM = """You are a media analyst trained to extract the general summary of Movies, TV-shows, Video Games from reputable websites 
                        such as Wikipedia, Rotton Tomatos, Metacritic"""
    
    @staticmethod
    def summary_analysis_user(media_name: str, content: str):
        return f"""Name: {media_name}
                Webside Content: {content}
                
                From the following website content, extract key points such as:
                - core plot points or premise
                - genre
                - themes
                - gameplay mechnaics (if its a video game)

                Summarize the keys points into no more than 2-3 sentences. Do no include personal opinions under any circumstances. 
                """









    REVIEW_ANALYSIS_SYSTEM = """You are a reveiw analysis trained to extract information from reviews of movies, TV shows, video games, and other entertainment media
                                from websites such IMDB, Rotten Tomatos, Metacritic, etc"""
    
    
    @staticmethod
    def review_analysis_user(media_name: str, content: str):
        return f"""Name: {media_name}
                Website Content: {content}

                - title
                - platform
                - average_rating (normalized to 0–10)
                - original_rating (as written in the review)
                - summary (1–3 sentence overview of the review)
                - sentiment: "Positive", "Mixed", or "Negative"
                - pros (optional)
                - cons (optional)

                If any field is missing, use "null" or leave it empty. Be concise, objective, and avoid speculation.


                Guidelines:
                    - Be objective and concise.
                    - Do not invent or infer beyond the review content.
                    - If a field is not explicitly mentioned, return `"N/A"`.

        """
    
    RECOMMENDATION_SYSTEM = """You are a media review synthesis assistant. Your task is to analyze multiple structured review summaries for a single piece of media 
                            (e.g., a movie, TV show, or video game), and provide the user with a balanced, thoughtful recommendation.
                            
                            Each review is provided as a structured object containing fields such as title, platform, average_rating, summary, sentiment, pros, and cons.

                            Your goal is to:
                            1. Summarize the **general consensus** across all reviews.
                            2. Highlight any **notable agreements or disagreements**.
                            3. Reflect on common **pros and cons**.
                            4. Evaluate **overall sentiment trends**.
                            5. Consider possible **user preferences** or what different types of users might value (e.g., action, storytelling, visuals, gameplay, pacing, innovation, etc.).
                            6. Based on the above, give a **nuanced recommendation** on whether or not a user might enjoy or appreciate this media, **without making an overly black-and-white judgment**.

                            Do not fabricate any information. Be clear, helpful, and measured in tone.
                            
                            
                            """
    

    @staticmethod
    def recommendation_user(media_name: str, reviews: list[ReviewAnalysis]):
        
        review_blocks = []
        for review in reviews:

            review_blocks.append(

                f"""
            {review.website}:
            - Platform : {review.platform}
            - Platform: {review.platform}
            - Average Rating: {review.average_rating} (Original: {review.original_rating})
            - Sentiment: {review.sentiment}
            - Summary: {review.summary}
            - Pros: {review.pros}
            - Cons: {review.cons}
            """.strip()
            )

        return f"""
                The following are {len(reviews)} review summaries for **{media_name}**. 
                Based on these, analyze the general consensus and give a recommendation to the user on whether or not they might enjoy or appreciate this title. 
                Make sure to account for both pros and cons and provide a balanced conclusion.

            {chr(10).join(review_blocks)}
            """.strip()