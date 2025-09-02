<template>
  <div class="movie-detail">
    <!-- Header -->
    <header class="header">
      <div class="container">
        <div class="logo">MovieDB</div>
        <nav class="nav">
          <ul>
            <li><a href="#">Movies</a></li>
            <li><a href="#">TV Shows</a></li>
            <li><a href="#">People</a></li>
          </ul>
        </nav>
        <div class="search">
          <input type="text" placeholder="Search..." />
        </div>
      </div>
    </header>

    <!-- Main Content -->
    <main class="main-content" v-if="movie">
      <!-- Backdrop and Poster -->
      <div class="backdrop" :style="backdropStyle">
        <div class="container">
          <div class="movie-header">
            <div class="poster">
              <img :src="movie.Poster" :alt="movie.Title" />
            </div>
            <div class="movie-info">
              <div class="title-section">
                <h1>{{ movie.Title }} <span class="year">({{ movie.Year }})</span></h1>
                <div class="facts">
                  <span class="certification">PG-13</span>
                  <span class="release-date">{{ formattedReleaseDate }}</span>
                  <span class="genres">{{ movie.Genre }}</span>
                  <span class="runtime">{{ movie.Runtime }}</span>
                </div>
              </div>

              <!-- Rating Section -->
              <div class="rating-section">
                <div class="user-score">
                  <div class="circular-progress" :style="progressStyle">
                    <span class="progress-text">{{ Math.round(movieRating * 10) }}%</span>
                  </div>
                  <span>User Score</span>
                </div>

                <div class="actions">
                  <button class="btn primary">
                    <span class="icon">▶</span> Play Trailer
                  </button>
                  <button class="btn secondary">
                    <span class="icon">+</span> Watchlist
                  </button>
                  <button class="btn secondary">
                    <span class="icon">♥</span> Favorite
                  </button>
                  <button class="btn secondary">
                    <span class="icon">↗</span> Rate
                  </button>
                </div>
              </div>

              <!-- Tagline -->
              <div class="tagline">
                <h2>{{ movie.Tagline || "They're back. And they're not alone." }}</h2>
              </div>

              <!-- Overview -->
              <div class="overview">
                <h3>Overview</h3>
                <p>{{ movie.Plot }}</p>
              </div>

              <!-- Crew -->
              <div class="crew">
                <div class="crew-member">
                  <h4>Director</h4>
                  <p>{{ movie.Director }}</p>
                </div>
                <div class="crew-member">
                  <h4>Writers</h4>
                  <p>{{ movie.Writer }}</p>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Streaming Options -->
      <div class="streaming">
        <div class="container">
          <h3>Now Streaming</h3>
          <div class="streaming-options">
            <div class="streaming-service">
              <div class="service-logo">Disney+</div>
              <button class="watch-btn">Watch Now</button>
            </div>
          </div>
        </div>
      </div>
    </main>

    <!-- Loading state -->
    <div v-else class="loading">
      <p>Loading movie data...</p>
    </div>
  </div>
</template>

<script>
import { ref, onMounted, computed } from 'vue';
import axios from 'axios';

export default {
  name: 'MovieDetail',
  setup() {
    const movie = ref(null);
    const movieRating = ref(0);

    // Fetch movie data
    const fetchMovieData = async () => {
      try {
        const response = await axios.get('http://www.omdbapi.com/?i=tt3896198&apikey=d2132124');
        movie.value = response.data;
        
        // Calculate rating percentage (convert 7.6/10 to 76%)
        if (movie.value.imdbRating) {
          movieRating.value = parseFloat(movie.value.imdbRating);
        }
      } catch (error) {
        console.error('Error fetching movie data:', error);
      }
    };

    onMounted(fetchMovieData);

    // Computed properties
    const formattedReleaseDate = computed(() => {
      if (!movie.value || !movie.value.Released) return '';
      const date = new Date(movie.value.Released);
      return date.toLocaleDateString('en-US', { 
        year: 'numeric', 
        month: 'long', 
        day: 'numeric' 
      });
    });

    const backdropStyle = computed(() => {
      if (!movie.value || !movie.value.Poster) return {};
      return {
        backgroundImage: `linear-gradient(rgba(0, 0, 0, 0.7), rgba(0, 0, 0, 0.8)), url(${movie.value.Poster})`,
        backgroundSize: 'cover',
        backgroundPosition: 'center'
      };
    });

    const progressStyle = computed(() => {
      return {
        background: `conic-gradient(#4caf50 0% ${movieRating.value * 10}%, #e0e0e0 ${movieRating.value * 10}% 100%)`
      };
    });

    return {
      movie,
      movieRating,
      formattedReleaseDate,
      backdropStyle,
      progressStyle
    };
  }
};
</script>

<style scoped>
/* Container */
.container {
  max-width: 1400px;
  margin: 0 auto;
  padding: 0 20px;
}

/* Header */
.header {
  background-color: #0d253f;
  padding: 15px 0;
  position: sticky;
  top: 0;
  z-index: 1000;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.5);
}

.header .container {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.logo {
  font-size: 24px;
  font-weight: bold;
  color: #01b4e4;
}

.nav ul {
  display: flex;
  list-style: none;
  gap: 20px;
}

.nav a {
  color: #ffffff;
  text-decoration: none;
  font-weight: 500;
  transition: color 0.3s;
}

.nav a:hover {
  color: #01b4e4;
}

.search input {
  padding: 8px 15px;
  border-radius: 20px;
  border: none;
  background-color: #1a3a52;
  color: #ffffff;
  width: 200px;
}

/* Main Content */
.main-content {
  min-height: 100vh;
}

.backdrop {
  padding: 40px 0;
  position: relative;
}

.movie-header {
  display: flex;
  gap: 30px;
}

.poster {
  flex: 0 0 300px;
}

.poster img {
  width: 100%;
  border-radius: 8px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.5);
}

.movie-info {
  flex: 1;
}

.title-section h1 {
  font-size: 2.5rem;
  margin-bottom: 10px;
}

.year {
  color: #aaa;
}

.facts {
  display: flex;
  gap: 10px;
  margin-top: 10px;
  flex-wrap: wrap;
}

.certification {
  background-color: #1a3a52;
  padding: 2px 8px;
  border-radius: 4px;
  font-size: 0.9rem;
}

.rating-section {
  display: flex;
  align-items: center;
  gap: 30px;
  margin: 20px 0;
}

.user-score {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 5px;
}

.circular-progress {
  width: 60px;
  height: 60px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  position: relative;
}

.circular-progress::before {
  content: '';
  position: absolute;
  width: 50px;
  height: 50px;
  border-radius: 50%;
  background-color: #0d253f;
}

.progress-text {
  position: relative;
  z-index: 1;
  font-weight: bold;
}

.actions {
  display: flex;
  gap: 10px;
  flex-wrap: wrap;
}

.btn {
  padding: 8px 15px;
  border-radius: 4px;
  border: none;
  background-color: #1a3a52;
  color: #ffffff;
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 5px;
  font-weight: 500;
  transition: background-color 0.3s;
}

.btn.primary {
  background-color: #01b4e4;
}

.btn:hover {
  background-color: #027db0;
}

.tagline {
  margin: 20px 0;
  font-style: italic;
  color: #aaa;
}

.overview {
  margin-bottom: 20px;
}

.overview h3 {
  margin-bottom: 10px;
  font-size: 1.2rem;
}

.crew {
  display: flex;
  gap: 30px;
}

.crew-member h4 {
  color: #aaa;
  font-size: 0.9rem;
  margin-bottom: 5px;
}

.streaming {
  background-color: #1a3a52;
  padding: 20px 0;
  margin-top: 20px;
}

.streaming h3 {
  margin-bottom: 15px;
}

.streaming-options {
  display: flex;
  gap: 15px;
}

.streaming-service {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 10px;
  padding: 15px;
  background-color: #0d253f;
  border-radius: 8px;
  width: 120px;
}

.service-logo {
  font-weight: bold;
  color: #01b4e4;
}

.watch-btn {
  background-color: #01b4e4;
  color: #ffffff;
  border: none;
  padding: 6px 12px;
  border-radius: 4px;
  cursor: pointer;
  font-weight: 500;
  transition: background-color 0.3s;
}

.watch-btn:hover {
  background-color: #027db0;
}

.loading {
  display: flex;
  justify-content: center;
  align-items: center;
  height: 50vh;
  font-size: 1.2rem;
}

/* Responsive Design */
@media (max-width: 1024px) {
  .movie-header {
    flex-direction: column;
  }
  
  .poster {
    max-width: 300px;
    margin: 0 auto;
  }
  
  .rating-section {
    flex-direction: column;
    align-items: flex-start;
  }
  
  .actions {
    width: 100%;
  }
}

@media (max-width: 768px) {
  .header .container {
    flex-direction: column;
    gap: 15px;
  }
  
  .nav ul {
    order: 3;
    width: 100%;
    justify-content: center;
  }
  
  .title-section h1 {
    font-size: 2rem;
  }
  
  .facts {
    flex-direction: column;
    gap: 5px;
  }
  
  .actions {
    justify-content: center;
  }
  
  .crew {
    flex-direction: column;
    gap: 15px;
  }
  
  .streaming-options {
    justify-content: center;
  }
}

@media (max-width: 480px) {
  .container {
    padding: 0 15px;
  }
  
  .title-section h1 {
    font-size: 1.8rem;
  }
  
  .poster {
    max-width: 100%;
  }
  
  .btn {
    padding: 6px 12px;
    font-size: 0.9rem;
  }
}
</style>