use crawlora_luma::{Client, LumaCategoriesParams, ModelLumaCategoriesResponse};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .luma
        .categories(Default::default())
        .await?;
    let data: ModelLumaCategoriesResponse = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
