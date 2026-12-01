require_relative "lib/crawlora/luma/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-luma"
  spec.version = Crawlora::Luma::VERSION
  spec.summary = "Luma API client for Crawlora (13 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Luma API. Access public event, calendar, category, and place discovery. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=luma-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-luma", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-luma/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
