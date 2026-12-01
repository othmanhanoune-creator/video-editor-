export const presets = [
  {
    "id": "b-studio-kinetic",
    "name": "Kinetic Editorial",
    "zh": "动态文字",
    "use": "Short product announcements",
    "cap": {
      "anim": "pop",
      "font": "Poppins ExtraBold",
      "size": 120,
      "hi": "BCE5CA",
      "per": 3,
      "pop": 110,
      "upper": false,
      "outline": 4
    },
    "layout": "crop",
    "hook": {
      "bg": false,
      "color": "FFFFFF",
      "outline": 6
    }
  },
  {
    "id": "b-studio-luxury",
    "name": "Premium Minimal",
    "zh": "高端极简",
    "use": "Premium collections and surface close-ups",
    "cap": {
      "anim": "none",
      "font": "Poppins ExtraBold",
      "size": 78,
      "color": "F2E9DB",
      "outline": 0,
      "shadow": true,
      "per": 5,
      "upper": false,
      "y": 82
    },
    "layout": "fit",
    "hook": {
      "show": false
    }
  },
  {
    "id": "b-studio-tech",
    "name": "Technical Explainer",
    "zh": "技术解说",
    "use": "Specifications and layer construction",
    "cap": {
      "anim": "box",
      "font": "Poppins ExtraBold",
      "size": 88,
      "hi": "294D42",
      "color": "FFFFFF",
      "per": 4,
      "outline": 0,
      "shadow": true,
      "upper": false,
      "y": 76
    },
    "layout": "fit",
    "hook": {
      "bg": true,
      "bgc": "E4EDE8",
      "color": "142D25"
    }
  },
  {
    "id": "b-studio-doc",
    "name": "Factory Documentary",
    "zh": "工厂纪实",
    "use": "Manufacturing, quality control and factory tours",
    "cap": {
      "anim": "none",
      "size": 84,
      "per": 5,
      "upper": false,
      "outline": 3,
      "shadow": true,
      "y": 85
    },
    "layout": "crop",
    "hook": {
      "show": false
    }
  },
  {
    "id": "b-studio-karaoke",
    "name": "Active Word",
    "zh": "逐词高亮",
    "use": "Mandarin or English presenter clips",
    "cap": {
      "anim": "fill",
      "font": "Poppins ExtraBold",
      "size": 105,
      "hi": "B7E5A5",
      "per": 4,
      "upper": false,
      "outline": 4
    },
    "layout": "crop",
    "hook": {
      "show": false
    }
  },
  {
    "id": "b-studio-compare",
    "name": "Split Comparison",
    "zh": "分屏对比",
    "use": "Product comparisons using compatible source footage",
    "cap": {
      "anim": "none",
      "size": 80,
      "per": 4,
      "upper": false,
      "outline": 3,
      "shadow": true,
      "y": 82
    },
    "layout": "split",
    "hook": {
      "bg": true,
      "bgc": "DDE8E2",
      "color": "172D25"
    }
  },
  {
    "id": "b-studio-expert",
    "name": "Expert Interview",
    "zh": "专家访谈",
    "use": "Sales engineer interviews and testimonials",
    "cap": {
      "anim": "none",
      "size": 88,
      "per": 5,
      "upper": false,
      "outline": 3,
      "shadow": true,
      "y": 79
    },
    "layout": "podcast",
    "hook": {
      "show": false
    }
  },
  {
    "id": "b-studio-hook",
    "name": "Bold Social Hook",
    "zh": "醒目开场",
    "use": "Short social clips and trade show teasers",
    "cap": {
      "anim": "pop",
      "font": "Anton",
      "size": 145,
      "hi": "E3DA9F",
      "per": 2,
      "pop": 112,
      "outline": 5
    },
    "layout": "crop",
    "hook": {
      "bg": true,
      "bgc": "EFEFE8",
      "color": "18201B"
    }
  },
  {
    "id": "b-studio-highlight",
    "name": "Keyword Spotlight",
    "zh": "重点词突出",
    "use": "Benefits, installation guidance and product features",
    "cap": {
      "anim": "box",
      "size": 102,
      "hi": "3A6850",
      "per": 3,
      "outline": 1,
      "shadow": true,
      "upper": false
    },
    "layout": "blur",
    "hook": {
      "show": false
    }
  },
  {
    "id": "b-studio-event",
    "name": "Trade Show Recap",
    "zh": "展会回顾",
    "use": "Exhibition highlights and brand updates",
    "cap": {
      "anim": "fill",
      "size": 95,
      "hi": "E2CA98",
      "per": 4,
      "upper": false,
      "outline": 4,
      "shadow": true,
      "y": 77
    },
    "layout": "crop",
    "hook": {
      "bg": true,
      "bgc": "263C32",
      "color": "FFFFFF"
    }
  }
] as const;
