{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 9,
   "id": "0edc6397",
   "metadata": {},
   "outputs": [],
   "source": [
    "import requests\n",
    "from bs4 import BeautifulSoup"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 10,
   "id": "03fe5445",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "The reponse code is: <Response [200]>\n"
     ]
    }
   ],
   "source": [
    "url =\"https://timesofindia.indiatimes.com\"\n",
    "response=requests.get(url)\n",
    "print(\"The reponse code is:\",response)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 12,
   "id": "1c1297b7",
   "metadata": {},
   "outputs": [],
   "source": [
    "soup=BeautifulSoup(response.text,\"html.parser\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 13,
   "id": "10890cff",
   "metadata": {},
   "outputs": [],
   "source": [
    "headlines=soup.find_all('h2')"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 14,
   "id": "9e5efff0",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Technology \n",
      "\n",
      "Education \n",
      "\n",
      "Also in News \n",
      "\n",
      "Entertainment \n",
      "\n",
      " Photostories   \n",
      "\n",
      "World of stars \n",
      "\n",
      "Connect \n",
      "\n",
      "Loop the Loop \n",
      "\n",
      "Location Guesser \n",
      "\n",
      "Mini Crossword \n",
      "\n",
      "Daily Crossword \n",
      "\n",
      "Classic Sudoku \n",
      "\n",
      "Health+ \n",
      "\n",
      "World \n",
      "\n",
      "Sports \n",
      "\n",
      " esports   \n",
      "\n",
      "International Sports \n",
      "\n",
      "City \n",
      "\n",
      "Lifestyle \n",
      "\n",
      "Health+ \n",
      "\n",
      "Style \n",
      "\n",
      "Relationships \n",
      "\n",
      "Beauty \n",
      "\n",
      "Parenting \n",
      "\n",
      "Food \n",
      "\n",
      "Travel \n",
      "\n",
      "astrology \n",
      "\n",
      "More \n",
      "\n",
      "    \n",
      "\n",
      "Visual Stories \n",
      "\n",
      "Trending \n",
      "\n",
      "Korean Wave \n",
      "\n",
      "Videos \n",
      "\n",
      "Astrology \n",
      "\n",
      "Astrology News \n",
      "\n",
      "Entertainment \n",
      "\n",
      "Reviews \n",
      "\n",
      "Music \n",
      "\n",
      "Events \n",
      "\n",
      "Business \n",
      "\n",
      "Technology \n",
      "\n",
      "Latest Mobiles \n",
      "\n",
      "Education \n",
      "\n",
      " From Across TOI   \n",
      "\n",
      "Times Ascent \n",
      "\n",
      "Travel \n",
      "\n",
      "Recipes & Food News \n",
      "\n",
      "Opinion and Features \n",
      "\n",
      "The Voice of Conscience \n",
      "\n",
      "News Visual Stories \n",
      "\n",
      "Auto \n",
      "\n"
     ]
    }
   ],
   "source": [
    "for headline in headlines:\n",
    "    print(headline.text,\"\\n\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "ac2d75d6",
   "metadata": {},
   "outputs": [],
   "source": []
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "75aee84a",
   "metadata": {},
   "outputs": [],
   "source": []
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "b409d985",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.9.12"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
