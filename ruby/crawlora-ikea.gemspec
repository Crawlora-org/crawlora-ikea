require_relative "lib/crawlora/ikea/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-ikea"
  spec.version = Crawlora::Ikea::VERSION
  spec.summary = "IKEA API client for Crawlora (9 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted IKEA API. Access product search, product details, categories, availability and store discovery. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=ikea-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-ikea", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-ikea/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
