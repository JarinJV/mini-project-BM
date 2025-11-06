import streamlit as st
import os
import sys
from datetime import datetime

sys.path.insert(0, 'src')

from db import get_session, ContentItem
from process_all import process_data
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

st.set_page_config(
    page_title="ReelSense - Behavioral Insight Engine",
    page_icon="🎭",
    layout="wide"
)

st.title("🎭 ReelSense: Behavioral Insight Engine")
st.markdown("*Analyzing Instagram content to understand behavioral and emotional patterns*")

st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["Overview", "Content Analysis", "Insights & Trends", "Process Data"])

def get_all_items():
    try:
        session = get_session()
        items = session.query(ContentItem).order_by(ContentItem.timestamp.desc()).all()
        session.close()
        return items
    except Exception as e:
        st.error(f"Database error: {str(e)}")
        return []

if page == "Overview":
    st.header("Project Overview")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""
        ### About ReelSense
        
        ReelSense is a behavioral insight engine that analyzes Instagram reels and posts to identify:
        
        - **Sentiment Patterns**: Positive, negative, or neutral emotional tones
        - **Emotion Analysis**: Detailed emotional context from content
        - **Topic Clustering**: Automatically groups content by themes
        - **Behavioral Trends**: How interests and emotions evolve over time
        
        ### Tech Stack
        
        - **Data Processing**: Python, Pandas
        - **AI/NLP**: Transformers (HuggingFace), Sentence-Transformers, Scikit-learn
        - **Speech-to-Text**: OpenAI Whisper API
        - **Database**: PostgreSQL with SQLAlchemy
        - **Visualization**: Streamlit, Plotly
        
        ### How It Works
        
        1. **Ingest**: Parse Instagram content manifest (captions, timestamps, media)
        2. **Transcribe**: Extract speech from video reels using Whisper
        3. **Analyze**: Run sentiment analysis and topic clustering on text
        4. **Store**: Save processed insights to PostgreSQL database
        5. **Visualize**: Interactive dashboard for exploring patterns
        """)
    
    with col2:
        st.markdown("### Quick Stats")
        
        items = get_all_items()
        
        if items:
            total_items = len(items)
            reels = sum(1 for i in items if i.type == 'reel')
            posts = sum(1 for i in items if i.type == 'post')
            positive_count = sum(1 for i in items if i.sentiment_label == 'POSITIVE')
            
            st.metric("Total Items", total_items)
            st.metric("Reels", reels)
            st.metric("Posts", posts)
            st.metric("Positive Sentiment", f"{(positive_count/total_items)*100:.1f}%")
        else:
            st.info("No data yet. Go to 'Process Data' to load sample content.")

elif page == "Content Analysis":
    st.header("Content Analysis")
    
    items = get_all_items()
    
    if not items:
        st.warning("No content analyzed yet. Please process data first.")
    else:
        st.subheader(f"📊 Analyzing {len(items)} items")
        
        for item in items:
            with st.expander(f"{item.id} - {item.type.upper()} ({item.timestamp.strftime('%Y-%m-%d')})"):
                col1, col2 = st.columns([2, 1])
                
                with col1:
                    st.markdown("**Caption:**")
                    st.write(item.caption if item.caption else "_No caption_")
                    
                    if item.transcript:
                        st.markdown("**Transcript:**")
                        st.write(item.transcript)
                    
                    if item.hashtags:
                        st.markdown("**Hashtags:**")
                        hashtags = item.hashtags.split(',')
                        st.write(' '.join([f"`#{tag}`" for tag in hashtags if tag]))
                
                with col2:
                    sentiment_color = "🟢" if item.sentiment_label == "POSITIVE" else "🔴"
                    st.metric("Sentiment", f"{sentiment_color} {item.sentiment_label}")
                    st.metric("Confidence", f"{item.sentiment_score:.2%}")
                    st.metric("Topic Cluster", item.topic)

elif page == "Insights & Trends":
    st.header("Insights & Trends")
    
    items = get_all_items()
    
    if not items:
        st.warning("No content analyzed yet. Please process data first.")
    else:
        df = pd.DataFrame([{
            'id': item.id,
            'type': item.type,
            'timestamp': item.timestamp,
            'sentiment': item.sentiment_label,
            'sentiment_score': item.sentiment_score,
            'topic': item.topic,
            'caption': item.caption
        } for item in items])
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Sentiment Distribution")
            sentiment_counts = df['sentiment'].value_counts()
            fig = px.pie(
                values=sentiment_counts.values,
                names=sentiment_counts.index,
                color=sentiment_counts.index,
                color_discrete_map={'POSITIVE': '#2ecc71', 'NEGATIVE': '#e74c3c'},
                title="Overall Sentiment Breakdown"
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.subheader("Topic Distribution")
            topic_counts = df['topic'].value_counts()
            fig = px.bar(
                x=topic_counts.index,
                y=topic_counts.values,
                labels={'x': 'Topic Cluster', 'y': 'Number of Items'},
                title="Content by Topic Cluster",
                color=topic_counts.values,
                color_continuous_scale='viridis'
            )
            st.plotly_chart(fig, use_container_width=True)
        
        st.subheader("Content Type Breakdown")
        type_counts = df['type'].value_counts()
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Reels", type_counts.get('reel', 0))
        with col2:
            st.metric("Posts", type_counts.get('post', 0))
        with col3:
            avg_sentiment = df['sentiment_score'].mean()
            st.metric("Avg Sentiment Score", f"{avg_sentiment:.2%}")
        
        st.subheader("Sentiment Over Time")
        df_sorted = df.sort_values('timestamp')
        fig = px.scatter(
            df_sorted,
            x='timestamp',
            y='sentiment_score',
            color='sentiment',
            size='sentiment_score',
            hover_data=['id', 'type'],
            title="Sentiment Scores Timeline",
            color_discrete_map={'POSITIVE': '#2ecc71', 'NEGATIVE': '#e74c3c'}
        )
        st.plotly_chart(fig, use_container_width=True)
        
        st.subheader("Topic Insights")
        for topic_id in sorted(df['topic'].unique()):
            topic_items = df[df['topic'] == topic_id]
            avg_sent = topic_items['sentiment_score'].mean()
            sentiment_dist = topic_items['sentiment'].value_counts()
            
            with st.expander(f"Topic {topic_id} - {len(topic_items)} items (Avg sentiment: {avg_sent:.2%})"):
                st.write(f"**Sentiment breakdown**: {dict(sentiment_dist)}")
                st.write("**Sample captions**:")
                for _, row in topic_items.head(3).iterrows():
                    st.markdown(f"- {row['caption'][:100]}...")

elif page == "Process Data":
    st.header("Process Instagram Data")
    
    st.markdown("""
    This section allows you to process your Instagram content and run the behavioral analysis pipeline.
    
    **Processing Steps:**
    1. Load content from `data/sample_manifest.json`
    2. Extract transcripts from video reels (using mock data for demo)
    3. Run sentiment analysis and topic clustering
    4. Store results in PostgreSQL database
    """)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("Data Source")
        manifest_exists = os.path.exists("data/sample_manifest.json")
        
        if manifest_exists:
            st.success("✅ Manifest file found: `data/sample_manifest.json`")
        else:
            st.warning("⚠️ No manifest file found. Sample data will be created.")
    
    with col2:
        st.subheader("Database")
        try:
            session = get_session()
            item_count = session.query(ContentItem).count()
            session.close()
            st.info(f"📊 Current database has {item_count} items")
        except:
            st.error("❌ Database connection issue")
    
    st.markdown("---")
    
    if st.button("🚀 Run Processing Pipeline", type="primary"):
        with st.spinner("Processing data..."):
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            try:
                from src.ingest import load_manifest, save_manifest
                
                status_text.text("Loading manifest...")
                progress_bar.progress(20)
                
                items = load_manifest()
                if not items:
                    st.warning("Creating sample data...")
                    from data.create_sample_data import create_sample_manifest
                    create_sample_manifest()
                    items = load_manifest()
                
                status_text.text("Processing transcripts...")
                progress_bar.progress(40)
                
                status_text.text("Running NLP analysis...")
                progress_bar.progress(60)
                
                status_text.text("Storing in database...")
                progress_bar.progress(80)
                
                process_data(use_mock_transcripts=True)
                
                progress_bar.progress(100)
                status_text.text("Processing complete!")
                
                st.success(f"✅ Successfully processed {len(items)} items!")
                st.balloons()
                
            except Exception as e:
                st.error(f"Error during processing: {str(e)}")
                st.exception(e)

st.sidebar.markdown("---")
st.sidebar.markdown("### About")
st.sidebar.info("""
**ReelSense** is a behavioral insight engine for Instagram content analysis.

Built with Streamlit, OpenAI, PostgreSQL, and HuggingFace Transformers.
""")
